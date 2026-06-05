"""
worker_adapter.py — AutoDevSecOps BaseWorker plugin for text-to-image generation.

This module is the **integration bridge** between the text-to-image satellite
project and the AutoDevSecOps governance pipeline.

How it works
------------
The AutoDevSecOps orchestrator calls ``execute(incident, triage_result)``
on any worker that implements ``BaseWorker``.  This adapter:

1. Extracts the image prompt from the incident ``log_text`` / ``metadata``.
2. Calls the Replicate FLUX.1-dev model (or DALL-E 3 as fallback).
3. Saves the output image to ``_output/`` and returns a ``DevelopmentResult``.
4. The QA / review / audit gates downstream remain unchanged — they receive
   the same ``DevelopmentResult`` shape regardless of which worker ran.

Usage in AutoDevSecOps
----------------------
Install this package into the pipeline's venv, then pass it as the worker::

    from text_to_image.worker_adapter import TextToImageWorker
    from autodevsecops.orchestrator import DevSecOpsOrchestrator

    orchestrator = DevSecOpsOrchestrator(
        config=config,
        worker=TextToImageWorker(),
    )

Or trigger via API with ``metadata.worker=text-to-image`` in the payload.

Tech stack (plugin-2026 branch)
--------------------------------
- Replicate FLUX.1-dev  (``black-forest-labs/flux-dev``) — 2026 state-of-art
- OpenAI DALL-E 3       (fallback when OPENAI_API_KEY set)
- No local GPU required — SaaS APIs only
"""
from __future__ import annotations

import os
import re
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    # Resolved at runtime — avoids hard dependency on autodevsecops package
    # when running text-to-image in standalone mode.
    from autodevsecops.models import DevelopmentResult, Incident, PriorFailure, TriageResult

# ---------------------------------------------------------------------------
# Lazy import of BaseWorker — the pipeline contract
# ---------------------------------------------------------------------------

try:
    from autodevsecops.base_worker import BaseWorker as _BaseWorker

    _BASE = _BaseWorker
except ImportError:
    # Standalone mode: autodevsecops not installed.
    # Use a no-op ABC so the module still imports and is testable.
    from abc import ABC, abstractmethod

    class _BaseWorkerStub(ABC):  # type: ignore[no-redef]
        @abstractmethod
        def execute(self, incident, triage_result, prior_failures=None): ...
        def rollback(self, incident) -> None: ...

    _BASE = _BaseWorkerStub  # type: ignore[assignment]


# ---------------------------------------------------------------------------
# Output directory
# ---------------------------------------------------------------------------

_OUTPUT_DIR = Path(__file__).parent / "_output"
_OUTPUT_DIR.mkdir(exist_ok=True)


# ---------------------------------------------------------------------------
# Backend: Replicate FLUX.1-dev (primary)
# ---------------------------------------------------------------------------

def _generate_via_replicate(prompt: str, output_path: Path) -> str:
    """
    Call Replicate FLUX.1-dev model and save the result.

    FLUX.1-dev (black-forest-labs/flux-dev) is the 2026 open-weight
    state-of-the-art text-to-image model — 12B params, 4x sharper than SDXL.

    Returns the local file path as a string.
    Raises RuntimeError on API failure.
    """
    import replicate  # type: ignore[import]
    import requests

    token = os.environ.get("REPLICATE_API_TOKEN", "")
    if not token:
        raise RuntimeError(
            "REPLICATE_API_TOKEN not set. "
            "Get a free token at https://replicate.com/account/api-tokens"
        )
    os.environ["REPLICATE_API_TOKEN"] = token

    # FLUX.1-dev — latest pinned version (June 2026)
    output = replicate.run(
        "black-forest-labs/flux-dev",
        input={
            "prompt": prompt,
            "num_outputs": 1,
            "aspect_ratio": "1:1",
            "output_format": "png",
            "guidance": 3.5,          # FLUX.1 native guidance scale
            "num_inference_steps": 28,
        },
    )
    # output is a list of FileOutput objects
    image_url = str(output[0])
    resp = requests.get(image_url, timeout=30)
    resp.raise_for_status()
    output_path.write_bytes(resp.content)
    return str(output_path)


# ---------------------------------------------------------------------------
# Backend: OpenAI DALL-E 3 (fallback)
# ---------------------------------------------------------------------------

def _generate_via_dalle3(prompt: str, output_path: Path) -> str:
    """
    Call OpenAI DALL-E 3 and save the result.

    Returns the local file path as a string.
    Raises RuntimeError on API failure or missing key.
    """
    import requests
    from openai import OpenAI  # type: ignore[import]

    api_key = os.environ.get("OPENAI_API_KEY", "")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY not set.")

    client = OpenAI(api_key=api_key)
    response = client.images.generate(
        model="dall-e-3",
        prompt=prompt,
        size="1024x1024",
        quality="hd",
        n=1,
    )
    image_url = response.data[0].url
    resp = requests.get(image_url, timeout=30)
    resp.raise_for_status()
    output_path.write_bytes(resp.content)
    return str(output_path)


# ---------------------------------------------------------------------------
# Prompt extraction helpers
# ---------------------------------------------------------------------------

_PROMPT_FIELD_RE = re.compile(r"prompt[:\s]+(.+)", re.IGNORECASE)


def _extract_prompt(incident: "Incident") -> str:
    """
    Extract an image generation prompt from the incident payload.

    Priority order:
    1. ``incident.metadata["image_prompt"]``   — explicit field
    2. ``incident.metadata["prompt"]``         — short alias
    3. First ``prompt:`` line in ``log_text``  — embedded in free text
    4. Full ``log_text`` truncated to 1000 chars — last resort
    """
    meta = getattr(incident, "metadata", {}) or {}
    if "image_prompt" in meta:
        return str(meta["image_prompt"])
    if "prompt" in meta:
        return str(meta["prompt"])
    log = getattr(incident, "log_text", "") or ""
    m = _PROMPT_FIELD_RE.search(log)
    if m:
        return m.group(1).strip()[:1000]
    return log[:1000]


# ---------------------------------------------------------------------------
# TextToImageWorker — BaseWorker plugin
# ---------------------------------------------------------------------------

class TextToImageWorker(_BASE):  # type: ignore[valid-type]
    """
    AutoDevSecOps BaseWorker plugin that generates images from text prompts.

    Backends (first available key wins):
    1. **Replicate FLUX.1-dev** — ``REPLICATE_API_TOKEN`` (free tier, recommended)
    2. **OpenAI DALL-E 3**      — ``OPENAI_API_KEY``

    The worker is injected into the orchestrator at startup::

        orchestrator = DevSecOpsOrchestrator(
            config=config,
            worker=TextToImageWorker(),
        )

    Incident payload expected fields (``metadata``):
    - ``image_prompt``  (str) — explicit prompt
    - ``prompt``        (str) — alias
    - ``output_prefix`` (str) — filename prefix for the saved image

    If no explicit prompt is provided the full ``log_text`` is used.
    """

    def execute(
        self,
        incident: "Incident",
        triage_result: "TriageResult",
        prior_failures: "list[PriorFailure] | None" = None,
    ) -> "DevelopmentResult":
        """
        Generate an image and return a DevelopmentResult.

        :param incident:       Normalised pipeline payload.
        :param triage_result:  Severity / root-cause (used for logging only).
        :param prior_failures: Previous failed attempts with QA output.
        :returns:              DevelopmentResult with success flag + output path.
        """
        from autodevsecops.models import DevelopmentResult  # inline to stay lazy

        prompt = _extract_prompt(incident)
        if not prompt:
            return DevelopmentResult(
                success=False,
                message="No image prompt found in incident payload.",
            )

        # Determine output filename
        meta = getattr(incident, "metadata", {}) or {}
        prefix = str(meta.get("output_prefix", f"incident_{incident.merge_request_iid}"))
        output_path = _OUTPUT_DIR / f"{prefix}.png"

        attempt = len(prior_failures) + 1 if prior_failures else 1

        # Backend selection: try Replicate first, fall back to DALL-E 3
        errors: list[str] = []
        for label, fn in [
            ("Replicate FLUX.1-dev", _generate_via_replicate),
            ("OpenAI DALL-E 3", _generate_via_dalle3),
        ]:
            try:
                saved_path = fn(prompt, output_path)
                return DevelopmentResult(
                    success=True,
                    message=(
                        f"Image generated via {label} (attempt {attempt}). "
                        f"Saved: {saved_path}"
                    ),
                    patched_files=[saved_path],
                )
            except Exception as exc:  # noqa: BLE001
                errors.append(f"{label}: {exc}")

        return DevelopmentResult(
            success=False,
            message=(
                f"All image backends failed (attempt {attempt}). "
                + " | ".join(errors)
            ),
        )

    def rollback(self, incident: "Incident") -> None:
        """
        Delete the generated image if the review gate rejects it.
        """
        meta = getattr(incident, "metadata", {}) or {}
        prefix = str(meta.get("output_prefix", f"incident_{incident.merge_request_iid}"))
        output_path = _OUTPUT_DIR / f"{prefix}.png"
        if output_path.exists():
            output_path.unlink()
