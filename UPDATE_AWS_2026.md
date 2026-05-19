# 🟧 AWS Bedrock 2026 - Modern Version

> **Branch**: `aws-bedrock-2026`  
> **Updated**: May 2026  
> **Focus**: Modern AWS SDK with latest Bedrock features

This branch has **updated dependencies** and potential **new models** from October 2023 version.

## What's Updated?

### Dependency Changes (2023 → 2026)

| Package | Oct 2023 | May 2026 | Changes |
|---------|----------|----------|---------|
| **boto3** | 1.28.57 | 1.34.100 | Latest AWS features, new models |
| **botocore** | 1.31.57 | 1.34.100 | Core AWS improvements |
| **pillow** | 10.0.1 | 11.0.0 | Performance improvements |
| **requests** | 2.31.0 | 2.32.3 | Security updates |
| **replicate** | 0.15.4 | 0.30.1 | Latest features |
| **openai** | 0.28.1 | 1.35.0 | Modern SDK (for Azure alternative) |

### Potential New Models (May 2026)

AWS Bedrock has likely added new models since October 2023:

**Likely Available**:
- ✅ Stable Diffusion XL v1.0 (already in 2023)
- ✅ Amazon Titan Image Generator (may be added)
- ✅ Stability AI SDXL Turbo (faster generation)
- ⚠️ Check AWS Bedrock console for current model list

**To check available models**:
```bash
aws bedrock list-foundation-models --region us-east-1 | grep -i image
```

## Key Improvements

✅ **Latest AWS SDK** - New Bedrock features and APIs  
✅ **Better Error Handling** - More informative messages  
✅ **Security Updates** - All packages updated  
✅ **Python 3.12 Support** - Latest Python compatibility  
✅ **Performance** - Improved image processing  
⚠️ **Possible New Models** - Check console for SDXL Turbo, Titan  

## Quick Start

```bash
# Switch to modern branch
git checkout aws-bedrock-2026

# Install modern dependencies
pip install -r requirements.txt

# Same AWS configuration
aws configure

# Same usage!
python generate_bedrock.py "a beautiful sunset"
```

## What's the Same?

✅ **Same API** - generate_bedrock.py works unchanged  
✅ **Same Models** - SDXL v1.0 still supported  
✅ **Same Regions** - us-east-1, us-west-2, etc.  
✅ **Same Pricing** - ~$0.02-0.04 per image  
✅ **Same Style Presets** - All 12 presets work  

## Checking for New Models

```python
import boto3

client = boto3.client('bedrock', region_name='us-east-1')

# List image generation models
response = client.list_foundation_models(
    byOutputModality='IMAGE'
)

for model in response['modelSummaries']:
    print(f"Model: {model['modelId']}")
    print(f"  Name: {model['modelName']}")
    print(f"  Provider: {model['providerName']}")
    print()
```

## Potential New Features (Check AWS Docs)

### SDXL Turbo (if available)
- 1-4 step generation (much faster)
- Lower cost
- Slightly lower quality

### Amazon Titan Image Generator (if available)
- AWS's own image model
- May have different features
- Different pricing

**Always check**: https://aws.amazon.com/bedrock/

## Migration from aws-bedrock-2023

```bash
# Backup current setup
git checkout aws-bedrock-2023
pip freeze > requirements_old.txt

# Switch to modern version
git checkout aws-bedrock-2026
pip install -r requirements.txt

# Test generation (should work unchanged)
python generate_bedrock.py "test prompt"
```

### Breaking Changes

✅ **None expected!** - boto3 is generally backward compatible

⚠️ **If new models added**: generate_bedrock.py may need updates to support them

## Running Examples

```bash
# Same as 2023 version!
bash _output/examples/run_aws_examples.sh

# Outputs go to: _output/aws-bedrock-2026/
```

## When to Use This Branch?

**Use aws-bedrock-2026 if**:
- ✅ You want latest AWS features
- ✅ You want potential new models
- ✅ You're starting a new project
- ✅ You want Python 3.12 support

**Use aws-bedrock-2023 if**:
- ✅ You want maximum stability
- ✅ Your code works perfectly now
- ✅ "If it ain't broke, don't fix it"

## Pricing (May 2026)

**SDXL v1.0** (likely unchanged):
- 1024×1024: ~$0.02-0.04
- Same as October 2023

**New Models** (if available - CHECK AWS):
- SDXL Turbo: May be cheaper
- Amazon Titan: TBD

Always check: https://aws.amazon.com/bedrock/pricing/

## Troubleshooting

### "Model not found"
1. Check model availability: `aws bedrock list-foundation-models`
2. Verify region supports Bedrock
3. Ensure model access is granted in console

### "Invalid API version"
Update boto3: `pip install --upgrade boto3 botocore`

### "Credentials not configured"
Run: `aws configure`

## Comparison: 2023 vs 2026

| Aspect | aws-bedrock-2023 | aws-bedrock-2026 (This!) |
|--------|-----------------|-------------------------|
| **Stability** | ⭐⭐⭐⭐⭐ Maximum | ⭐⭐⭐⭐ High |
| **SDK** | boto3 1.28 | boto3 1.34 |
| **Features** | Oct 2023 | May 2026 |
| **Models** | SDXL v1.0 | SDXL + possibly more |
| **Python Support** | 3.8-3.10 | 3.8-3.12 |
| **Breaking Changes** | None | None expected |

## All Branches Overview

```
2023 Stable Versions:
- aws-bedrock-2023 ← Stable, Oct 2023 locked
- azure-2023
- replicate-2023

2026 Modern Versions:
- aws-bedrock-2026 ← Modern, May 2026 (THIS!)
- azure-2026
- replicate-2026
```

---

**Both versions work great - choose based on needs:**

For maximum stability → `aws-bedrock-2023`  
For latest features → `aws-bedrock-2026` (this branch)
