#!/usr/bin/env python3
"""
Version Information - Legacy 2023 Branch
Displays the locked dependency versions
"""

def print_versions():
    """Print version information for all major dependencies"""
    print("=" * 60)
    print("TEXT-TO-IMAGE GENERATOR - LEGACY 2023 VERSION")
    print("=" * 60)
    print()
    print("📦 Dependency Versions (Locked to October 2023)")
    print("-" * 60)
    
    versions = {
        "diffusers": "0.21.4",
        "transformers": "4.34.1",
        "torch": "2.0.1",
        "torchvision": "0.15.2",
        "gradio": "3.50.2",
        "pillow": "10.0.1",
        "accelerate": "0.23.0",
        "xformers": "0.0.22 (optional)",
        "safetensors": "0.3.3",
        "replicate": "0.15.4",
        "openai": "0.28.1",
        "requests": "2.31.0",
    }
    
    for package, version in versions.items():
        print(f"  {package:<20} {version}")
    
    print()
    print("-" * 60)
    print("🎨 Default Models")
    print("-" * 60)
    print("  Primary:   runwayml/stable-diffusion-v1-5 ⭐")
    print("  Fallback:  CompVis/stable-diffusion-v1-4")
    print("  Advanced:  stabilityai/stable-diffusion-2-1")
    print()
    print("-" * 60)
    print("💾 System Requirements")
    print("-" * 60)
    print("  Python:    3.8 - 3.10 (3.9 recommended)")
    print("  CUDA:      11.3+ (11.7-11.8 recommended)")
    print("  GPU VRAM:  4GB minimum (SD 1.5)")
    print("  RAM:       6GB minimum")
    print("  Disk:      ~4GB for models")
    print()
    print("-" * 60)
    print("📅 Release Dates (Maturity)")
    print("-" * 60)
    print("  SD 1.5:        April 2022  (18 months mature)")
    print("  PyTorch 2.0:   March 2023  (7 months mature)")
    print("  Diffusers 0.21: Oct 2023   (current stable)")
    print("  Gradio 3.50:   Oct 2023    (pre-v4, stable)")
    print()
    print("=" * 60)
    print()
    print("✅ Why Legacy 2023?")
    print()
    print("  • Maximum stability - battle-tested in production")
    print("  • Lower requirements - runs on 4GB GPUs")
    print("  • Better documentation - 18+ months of tutorials")
    print("  • Reproducible - locked versions never change")
    print("  • Proven track record - used by thousands")
    print()
    print("📖 Documentation:")
    print("  • LEGACY_2023.md - Detailed version info")
    print("  • README.md - Getting started guide")
    print("  • COMPARISON.md - Feature comparison")
    print()
    print("🔄 Switch Branches:")
    print("  git checkout master       # Latest features")
    print("  git checkout legacy-2023  # This stable version")
    print()
    
    # Try to import and show actual versions
    print("=" * 60)
    print("🔍 Checking Installed Versions...")
    print("=" * 60)
    print()
    
    packages_to_check = [
        "torch",
        "diffusers",
        "transformers",
        "gradio",
        "PIL"
    ]
    
    for package in packages_to_check:
        try:
            if package == "PIL":
                import PIL
                version = PIL.__version__
                name = "Pillow"
            else:
                module = __import__(package)
                version = module.__version__
                name = package
            
            expected = versions.get(name.lower(), "N/A")
            match = "✓" if version.startswith(expected.split()[0]) else "⚠"
            print(f"  {match} {name:<20} {version} (expected: {expected})")
        except ImportError:
            print(f"  ✗ {package:<20} Not installed")
        except AttributeError:
            print(f"  ? {package:<20} Version unavailable")
    
    print()
    print("=" * 60)


if __name__ == "__main__":
    print_versions()
