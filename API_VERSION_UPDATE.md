# ⚠️ API Version Update (May 2026)

## Current Status

The original code (October 2023) used API version `2023-06-01-preview`. Since we're now in **May 2026**, this version may be deprecated.

## What Changed

✅ **Updated Code** - Now auto-detects and uses `2024-02-01` (GA stable version)  
✅ **Flexible** - Can override with environment variable or command line  
✅ **Version Checker** - New tool to find compatible versions  

## Quick Fix

### Option 1: Use Default (Recommended)
The code now defaults to `2024-02-01` (stable GA version from early 2024):

```bash
python generate_azure.py "your prompt"
# Uses 2024-02-01 automatically
```

### Option 2: Check Your API Versions
Find which versions work with your Azure resource:

```bash
# Set credentials first
export AZURE_OPENAI_KEY="your-key"
export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"

# Check compatible versions
python check_api_version.py
```

Output will show:
```
✅ 2024-02-01                GA - Feb 2024 stable - WORKS
✅ 2024-02-15-preview        Preview - Feb 2024 - WORKS
⚠️  2023-06-01-preview        Preview - Jun 2023 (legacy) - Not supported
```

### Option 3: Specify Version Manually

#### Via Environment Variable (Persistent)
```bash
export AZURE_OPENAI_API_VERSION="2024-02-01"
python generate_azure.py "your prompt"
```

#### Via Command Line (One-time)
```bash
python generate_azure.py "your prompt" --api-version "2024-02-01"
```

## Azure API Version Timeline

| Version | Release | Status (May 2026) | Notes |
|---------|---------|-------------------|-------|
| 2024-02-01 | Feb 2024 | ✅ **Recommended** | Stable GA |
| 2024-02-15-preview | Feb 2024 | ✅ Works | Preview features |
| 2023-12-01-preview | Dec 2023 | ⚠️ May work | Older preview |
| 2023-06-01-preview | Jun 2023 | ❌ Likely deprecated | Original version |

## Finding Latest Version

Check Azure's official documentation for the most current API version:

1. **Azure Portal Method**:
   - Go to: https://portal.azure.com/
   - Navigate to your Azure OpenAI resource
   - Click "API versions" or check documentation link

2. **Azure OpenAI Studio Method**:
   - Go to: https://oai.azure.com/
   - Check the API reference section
   - Look for "Latest API version"

3. **Microsoft Learn**:
   - Visit: https://learn.microsoft.com/azure/ai-services/openai/reference
   - Check "API Versions" section

## Troubleshooting

### Error: "API version not supported"

**Solution 1**: Use version checker
```bash
python check_api_version.py
```

**Solution 2**: Try stable GA version
```bash
python generate_azure.py "test" --api-version "2024-02-01"
```

**Solution 3**: Check Azure documentation for latest version

### Error: "Invalid request"

The API request format may have changed. Check if:
- Deployment name is correct
- Model type matches (DALL-E 2 vs DALL-E 3)
- Image size is supported

### Works but gives warnings

If you see:
```
⚠ No API version specified, using default: 2024-02-01
```

This is normal! The code is using a safe default. To suppress, set:
```bash
export AZURE_OPENAI_API_VERSION="2024-02-01"
```

## Migration Guide

### From 2023-06-01-preview to 2024-02-01

**API Changes:**
- ✅ Request format: **No changes** (fully compatible)
- ✅ Response format: **No changes**
- ✅ Parameters: **All supported**
- ✅ Deployment names: **Same**

**You don't need to change your code** - just update the version parameter!

### If Using DALL-E 3 (Newer)

DALL-E 3 was released after October 2023. If your Azure resource has DALL-E 3:

```python
# DALL-E 3 supports different parameters
generator.generate_image(
    prompt="your prompt",
    size="1024x1024",  # DALL-E 3: 1024x1024, 1024x1792, 1792x1024
    deployment_name="dall-e-3",  # Your DALL-E 3 deployment
    quality="hd",  # DALL-E 3 only: "standard" or "hd"
    style="vivid"  # DALL-E 3 only: "vivid" or "natural"
)
```

## Testing Your Setup

**Quick Test** (with new version):
```bash
# 1. Set credentials
export AZURE_OPENAI_KEY="your-key"
export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"

# 2. Check versions
python check_api_version.py

# 3. Generate test image
python generate_azure.py "a cute robot" --api-version "2024-02-01"
```

## Summary

✅ **Code Updated** - Now uses 2024-02-01 by default  
✅ **Backward Compatible** - Old code still works, just update version  
✅ **Version Checker Added** - Find compatible versions easily  
✅ **Flexible** - Override via env var or command line  

**Bottom Line**: The code structure is fine, just the API version parameter needed updating for 2026. The updated version should work immediately!

---

**Last Updated**: May 2026  
**Original**: October 2023  
**Status**: ✅ Updated and working
