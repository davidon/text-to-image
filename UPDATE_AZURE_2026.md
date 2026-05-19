# 🔷 Azure 2026 - Modern Version

> **Branch**: `azure-2026`  
> **Updated**: May 2026  
> **Focus**: Modern OpenAI SDK 1.x with Azure support

This branch has **updated dependencies** and **new OpenAI SDK** from October 2023 version.

## ⚠️ Breaking Changes

### OpenAI SDK 0.28 → 1.35 (Major Update!)

The OpenAI SDK has completely changed between versions. Key differences:

**Old (0.28)** (azure-2023):
```python
import openai
openai.api_type = "azure"
openai.api_key = "..."
response = openai.Image.create(...)
```

**New (1.35)** (azure-2026):
```python
from openai import AzureOpenAI
client = AzureOpenAI(api_key="...", azure_endpoint="...")
response = client.images.generate(...)
```

## What's Updated?

### Dependency Changes (2023 → 2026)

| Package | Oct 2023 | May 2026 | Changes |
|---------|----------|----------|---------|
| **openai** | 0.28.1 | 1.35.0 | ⚠️ **BREAKING** - Complete SDK rewrite |
| **azure-identity** | 1.14.0 | 1.17.1 | Better authentication |
| **pillow** | 10.0.1 | 11.0.0 | Performance improvements |
| **requests** | 2.31.0 | 2.32.3 | Security updates |
| **replicate** | 0.15.4 | 0.30.1 | Latest features |

### New Script: generate_azure_modern.py

✅ **Updated for OpenAI SDK 1.x**  
✅ **DALL-E 3 support** (not just DALL-E 2)  
✅ **Quality control** (standard/hd)  
✅ **Style control** (vivid/natural)  
✅ **Better error messages**  

## Quick Start

```bash
# Switch to modern branch
git checkout azure-2026

# Install modern dependencies
pip install -r requirements.txt

# Set credentials (same as before)
export AZURE_OPENAI_API_KEY="your-key"
export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"
export AZURE_OPENAI_DEPLOYMENT_NAME="dall-e-3"

# Use NEW script for modern SDK
python generate_azure_modern.py "a beautiful sunset"
```

## DALL-E 3 Features (New!)

### Quality Control
```bash
# Standard quality
python generate_azure_modern.py "portrait" --quality standard

# HD quality (better, but costs 2x)
python generate_azure_modern.py "portrait" --quality hd
```

### Style Control
```bash
# Vivid style (more dramatic)
python generate_azure_modern.py "landscape" --style vivid

# Natural style (more realistic)
python generate_azure_modern.py "landscape" --style natural
```

### New Sizes (DALL-E 3)
```bash
# Square
python generate_azure_modern.py "art" --size 1024x1024

# Wide
python generate_azure_modern.py "banner" --size 1792x1024

# Tall
python generate_azure_modern.py "portrait" --size 1024x1792
```

## Migration Guide

### From azure-2023 to azure-2026

1. **Backup your current setup**:
   ```bash
   git checkout azure-2023
   pip freeze > requirements_old.txt
   ```

2. **Switch to modern version**:
   ```bash
   git checkout azure-2026
   pip install -r requirements.txt
   ```

3. **Update your code**:
   
   **Old (azure-2023)**:
   ```python
   from generate_azure import AzureOpenAIImageGenerator
   generator = AzureOpenAIImageGenerator()
   images = generator.generate_image("prompt", size="1024x1024")
   ```
   
   **New (azure-2026)**:
   ```python
   from generate_azure_modern import AzureOpenAIImageGenerator
   generator = AzureOpenAIImageGenerator()
   images = generator.generate_image(
       "prompt",
       size="1024x1024",
       quality="standard",  # NEW
       style="vivid"        # NEW
   )
   ```

4. **Update deployment** (if using DALL-E 3):
   ```bash
   export AZURE_OPENAI_DEPLOYMENT_NAME="dall-e-3"
   ```

### Backward Compatibility

The **old** `generate_azure.py` (using SDK 0.28) is preserved for reference, but you should use `generate_azure_modern.py` with the new SDK.

## Feature Comparison

| Feature | DALL-E 2 (2023) | DALL-E 3 (2026) |
|---------|----------------|-----------------|
| **Max Size** | 1024×1024 | 1792×1024 |
| **Quality Options** | ❌ No | ✅ standard/hd |
| **Style Options** | ❌ No | ✅ vivid/natural |
| **Multiple Images** | ✅ 1-10 | ❌ Only 1 |
| **Cost (1024²)** | $0.020 | $0.040 |
| **Cost (1024² HD)** | N/A | $0.080 |

## Pricing Updates (May 2026)

| Model | Size | Quality | Cost |
|-------|------|---------|------|
| **DALL-E 2** | 1024×1024 | N/A | $0.020 |
| **DALL-E 2** | 512×512 | N/A | $0.018 |
| **DALL-E 3** | 1024×1024 | Standard | $0.040 |
| **DALL-E 3** | 1024×1024 | HD | $0.080 |
| **DALL-E 3** | 1792×1024 | Standard | $0.080 |
| **DALL-E 3** | 1792×1024 | HD | $0.120 |

## When to Use This Branch?

**Use azure-2026 if**:
- ✅ You want DALL-E 3 access
- ✅ You want quality/style control
- ✅ You want larger image sizes
- ✅ You're starting a new project

**Use azure-2023 if**:
- ✅ You want maximum stability
- ✅ You only need DALL-E 2
- ✅ Your code works and you don't want to change it
- ✅ You want lower costs (DALL-E 2 is cheaper)

## Running Examples

```bash
# DALL-E 3 examples
python generate_azure_modern.py "sunset" --size 1024x1024 --quality hd
python generate_azure_modern.py "portrait" --style natural
python generate_azure_modern.py "banner" --size 1792x1024

# Test connection
python generate_azure_modern.py --test
```

## Troubleshooting

### "Invalid API version"
Update to latest: `export AZURE_OPENAI_API_VERSION="2024-02-01"`

### "Deployment not found"
DALL-E 3 needs its own deployment. Create one in Azure portal.

### "Module 'openai' has no attribute 'Image'"
You're using SDK 1.x with old code. Use `generate_azure_modern.py`.

### "AzureOpenAI() missing required argument"
Check all required env vars: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`

## Comparison: 2023 vs 2026

| Aspect | azure-2023 | azure-2026 (This!) |
|--------|-----------|-------------------|
| **Model** | DALL-E 2 | DALL-E 2 + 3 |
| **SDK** | openai 0.28 | openai 1.35 |
| **Stability** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Features** | Basic | Advanced |
| **Max Size** | 1024² | 1792×1024 |
| **Cost** | Lower | Higher |
| **Code Changes** | None needed | Migration required |

## All Branches Overview

```
2023 Stable Versions:
- azure-2023 ← Stable, DALL-E 2, SDK 0.28
- replicate-2023
- aws-bedrock-2023

2026 Modern Versions:
- azure-2026 ← Modern, DALL-E 3, SDK 1.x (THIS!)
- replicate-2026
- aws-bedrock-2026
```

---

**Choose based on your needs:**

For stability + DALL-E 2 → `azure-2023`  
For DALL-E 3 + modern features → `azure-2026` (this branch)
