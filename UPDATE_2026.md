# 🟢 Replicate 2026 - Modern Version

> **Branch**: `replicate-2026`  
> **Updated**: May 2026  
> **Focus**: Modern Replicate API with latest features

This branch has **updated dependencies** from the stable October 2023 version.

## What's Updated?

### Dependency Changes (2023 → 2026)

| Package | Oct 2023 | May 2026 | Changes |
|---------|----------|----------|---------|
| **replicate** | 0.15.4 | 0.30.1 | Modern API, better error handling |
| **pillow** | 10.0.1 | 11.0.0 | Performance improvements |
| **requests** | 2.31.0 | 2.32.3 | Security updates |
| **boto3** | 1.28.57 | 1.34.100 | Latest AWS features |
| **openai** | 0.28.1 | 1.35.0 | New SDK architecture |
| **azure-identity** | 1.14.0 | 1.17.1 | Better auth |

### Key Improvements

✅ **Faster API** - Latest Replicate client optimizations  
✅ **Better Error Handling** - More informative error messages  
✅ **Security Updates** - All packages updated for security  
✅ **Python 3.12 Support** - Compatible with latest Python  
✅ **Performance** - Improved image processing with Pillow 11  

## Quick Start

```bash
# You're on the modern branch!
git checkout replicate-2026

# Install modern dependencies
pip install -r requirements.txt

# Same usage as before!
export REPLICATE_API_TOKEN="r8_your_token_here"
python generate_replicate.py "a beautiful sunset"
```

## What's the Same?

✅ **Free Tier** - Still available!  
✅ **API** - Same generation interface  
✅ **Models** - SDXL and SD 1.5 still supported  
✅ **Usage** - All scripts work the same way  

## Migration from 2023 Branch

If you're on `replicate-2023` and want to upgrade:

```bash
# Backup your current setup
git checkout replicate-2023
pip freeze > requirements_old.txt

# Switch to modern version
git checkout replicate-2026
pip install -r requirements.txt

# Test generation
python generate_replicate.py "test prompt"
```

### Potential Issues

⚠️ **OpenAI SDK Breaking Change**: If you use Azure, the OpenAI SDK has major changes in 1.x. The generate_azure.py script may need updates.

⚠️ **Replicate API**: The 0.30.x client has minor API changes, but our script is compatible.

## When to Use This Branch?

**Use replicate-2026 if**:
- ✅ You want latest features
- ✅ You're starting a new project
- ✅ You need Python 3.12 support
- ✅ You want security updates

**Use replicate-2023 if**:
- ✅ You want maximum stability
- ✅ You're on older Python (3.8-3.10)
- ✅ You have working code that might break
- ✅ You prefer "if it works, don't touch it"

## Running Examples

```bash
# Same as 2023 version!
bash _output/examples/run_replicate_examples.sh

# Outputs go to: _output/replicate-2026/
```

## Documentation

- [README_REPLICATE.md](README_REPLICATE.md) - Main docs (same as 2023)
- [REPLICATE_SETUP.md](REPLICATE_SETUP.md) - Setup guide (same process)
- [UPDATE_2026.md](UPDATE_2026.md) - This file

## Comparison: 2023 vs 2026

| Aspect | replicate-2023 | replicate-2026 (This!) |
|--------|---------------|----------------------|
| **Stability** | ⭐⭐⭐⭐⭐ Maximum | ⭐⭐⭐⭐ High |
| **Features** | ⭐⭐⭐ Oct 2023 | ⭐⭐⭐⭐⭐ Latest |
| **Security** | ⭐⭐⭐ Good | ⭐⭐⭐⭐⭐ Best |
| **Python Support** | 3.8-3.10 | 3.8-3.12 |
| **Performance** | ⭐⭐⭐⭐ Good | ⭐⭐⭐⭐⭐ Better |
| **Breaking Changes** | None | Minor (handled) |

## All Branches Overview

```
2023 Stable Versions:
- replicate-2023 ← Stable, October 2023 locked
- azure-2023
- aws-bedrock-2023
- local-model-2023

2026 Modern Versions:
- replicate-2026 ← Modern, May 2026 (THIS!)
- azure-2026
- aws-bedrock-2026

Other:
- master ← Latest local implementation
```

---

**Both replicate-2023 and replicate-2026 work great - choose based on your needs!**

For maximum stability → `replicate-2023`  
For latest features → `replicate-2026` (this branch)
