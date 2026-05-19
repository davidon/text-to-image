# 🌳 Complete Branch Overview

This repository has **8 branches** organized into stable 2023 versions and modern 2026 versions.

## Quick Reference

| Branch | Year | Type | Model/Service | Free Tier? | Status |
|--------|------|------|---------------|------------|--------|
| **replicate-2023** | 2023 | SaaS | SDXL + SD 1.5 | ✅ Yes | Stable |
| **replicate-2026** | 2026 | SaaS | SDXL + SD 1.5 | ✅ Yes | Modern |
| **azure-2023** | 2023 | SaaS | DALL-E 2 | ❌ No | Stable |
| **azure-2026** | 2026 | SaaS | DALL-E 3 | ❌ No | Modern |
| **aws-bedrock-2023** | 2023 | SaaS | SDXL v1.0 | ❌ No | Stable |
| **aws-bedrock-2026** | 2026 | SaaS | SDXL v1.0+ | ❌ No | Modern |
| **local-model-2023** | 2023 | Local | SD 1.5 | N/A | Stable |
| **master** | Latest | Local | Modern SD | N/A | Latest |

## 🎯 Which Branch Should I Use?

### For Free Tier (Best for Learning/Testing)
```bash
git checkout replicate-2023      # Stable, October 2023 locked
# or
git checkout replicate-2026      # Modern, May 2026 updated
```
- **Free**: $5-10 credits (~200-500 images)
- **Small SaaS**: Developer-friendly
- **Models**: SDXL + SD 1.5

### For Enterprise (Azure Cloud)
```bash
git checkout azure-2023          # DALL-E 2, stable SDK 0.28
# or
git checkout azure-2026          # DALL-E 3, modern SDK 1.x
```
- **Azure 2023**: Maximum stability, DALL-E 2
- **Azure 2026**: DALL-E 3, quality/style control, larger sizes

### For Enterprise (AWS Cloud)
```bash
git checkout aws-bedrock-2023    # Stable boto3, Oct 2023
# or
git checkout aws-bedrock-2026    # Modern boto3, May 2026
```
- **Both**: Stable Diffusion XL with 12 style presets
- **2026**: Latest AWS features, potential new models

### For Local/Offline (No Internet Required)
```bash
git checkout local-model-2023    # Stable SD 1.5, Oct 2023 locked
# or
git checkout master              # Latest features, modern
```
- **Needs GPU**: 4GB+ VRAM recommended
- **Free**: After initial GPU purchase
- **Private**: All data stays local

## 📊 Detailed Comparison

### 2023 Stable Versions

**Characteristics**:
- ✅ Maximum stability
- ✅ October 2023 locked dependencies
- ✅ Battle-tested, production-ready
- ✅ "If it works, don't touch it"

| Branch | Primary Use | Cost/Image | Setup Time |
|--------|------------|------------|------------|
| **replicate-2023** | Free tier testing | ~$0.02 | 5 min |
| **azure-2023** | Azure ecosystem | ~$0.018 | 15 min |
| **aws-bedrock-2023** | AWS ecosystem | ~$0.02 | 20 min |
| **local-model-2023** | Offline/privacy | FREE | 1-2 hours |

### 2026 Modern Versions

**Characteristics**:
- ✅ Latest features
- ✅ May 2026 updated dependencies
- ✅ Python 3.12 support
- ✅ Security updates
- ⚠️ Minor breaking changes (handled)

| Branch | Primary Use | Cost/Image | Key Updates |
|--------|------------|------------|-------------|
| **replicate-2026** | Free tier (modern) | ~$0.02 | SDK 0.30.1, better errors |
| **azure-2026** | DALL-E 3 features | ~$0.04 | SDK 1.x, quality/style |
| **aws-bedrock-2026** | Latest AWS | ~$0.02 | boto3 1.34, new models? |

## 🔄 Migration Paths

### From 2023 → 2026

**Replicate**:
```bash
git checkout replicate-2026
pip install -r requirements.txt
# Same API, just updated packages!
```
✅ No code changes needed

**Azure** (⚠️ Breaking changes):
```bash
git checkout azure-2026
pip install -r requirements.txt
# Use generate_azure_modern.py (new SDK)
```
⚠️ SDK changed 0.28 → 1.35

**AWS**:
```bash
git checkout aws-bedrock-2026
pip install -r requirements.txt
# Same API!
```
✅ No code changes needed

## 📚 Documentation Map

### Global Docs (on all/most branches)
- **README.md** - Branch-specific overview
- **requirements.txt** - Dependencies
- **_output/** - Examples directory

### SaaS-Specific
- **REPLICATE_SETUP.md** - Replicate setup
- **AZURE_SETUP.md** - Azure setup
- **AWS_BEDROCK_SETUP.md** - AWS setup

### 2026-Specific
- **UPDATE_2026.md** - Replicate migration
- **UPDATE_AZURE_2026.md** - Azure migration (important!)
- **UPDATE_AWS_2026.md** - AWS migration

## 💰 Cost Comparison

### Per 100 Images (1024×1024)

| Service | 2023 | 2026 | Notes |
|---------|------|------|-------|
| **Replicate SDXL** | $2.00 | $2.00 | Same pricing |
| **Replicate SD15** | $0.50 | $0.50 | Same pricing |
| **Azure DALL-E 2** | $1.80 | $1.80 | Still available |
| **Azure DALL-E 3** | N/A | $4.00 | New in 2026 |
| **Azure DALL-E 3 HD** | N/A | $8.00 | New in 2026 |
| **AWS SDXL** | $2.00 | $2.00 | Same pricing |
| **Local** | FREE | FREE | GPU needed |

### Monthly Cost (10 images/day)

| Service | Cost/Month | Free Tier? |
|---------|-----------|------------|
| **Replicate** | $6.00 | ✅ $5-10 credits |
| **Azure DALL-E 2** | $5.40 | ❌ No |
| **Azure DALL-E 3** | $12.00 | ❌ No |
| **AWS Bedrock** | $6.00 | ❌ No |
| **Local** | FREE | N/A |

## 🚀 Quick Start Examples

### 1. Try Free Tier (Recommended!)
```bash
git checkout replicate-2023  # or replicate-2026
export REPLICATE_API_TOKEN="r8_your_token"
pip install -r requirements.txt
python generate_replicate.py "a beautiful sunset"
```

### 2. Enterprise Azure
```bash
git checkout azure-2026  # for DALL-E 3
export AZURE_OPENAI_API_KEY="your-key"
export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"
export AZURE_OPENAI_DEPLOYMENT_NAME="dall-e-3"
pip install -r requirements.txt
python generate_azure_modern.py "a beautiful sunset"
```

### 3. Enterprise AWS
```bash
git checkout aws-bedrock-2023  # or 2026
aws configure
pip install -r requirements.txt
python generate_bedrock.py "a beautiful sunset" --style photographic
```

### 4. Local Generation
```bash
git checkout local-model-2023  # or master
pip install -r requirements.txt  # Large download!
python generate_local.py "a beautiful sunset"
```

## 📁 Running Examples

All branches have example scripts in `_output/examples/`:

```bash
# After checking out a branch:
bash _output/examples/run_replicate_examples.sh
bash _output/examples/run_replicate_2026_examples.sh
bash _output/examples/run_azure_examples.sh
bash _output/examples/run_azure_2026_examples.sh
bash _output/examples/run_aws_examples.sh
bash _output/examples/run_aws_2026_examples.sh
bash _output/examples/run_local_examples.sh
bash _output/examples/run_master_examples.sh
```

See [_output/README.md](_output/README.md) for details.

## 🎓 Recommendations

### For Learning/Experimenting
→ **replicate-2023** or **replicate-2026** (free tier!)

### For Production (Cloud)
→ **2023 versions** (maximum stability)  
→ Upgrade to **2026** when needed

### For Production (Local)
→ **local-model-2023** (stable) or **master** (latest features)

### For New Projects
→ **2026 versions** (latest features, security updates)

### For Existing Projects
→ Stay on **2023** unless you need new features

## 🔍 Feature Matrix

| Feature | replicate | azure-2023 | azure-2026 | aws | local |
|---------|-----------|------------|------------|-----|-------|
| **Free Tier** | ✅ | ❌ | ❌ | ❌ | ✅ |
| **Multiple Models** | ✅ | ❌ | ❌ | ❌ | ✅ |
| **Style Presets** | ❌ | ❌ | ✅ | ✅ | Limited |
| **Quality Control** | ❌ | ❌ | ✅ | ❌ | ✅ |
| **Offline** | ❌ | ❌ | ❌ | ❌ | ✅ |
| **GPU Needed** | ❌ | ❌ | ❌ | ❌ | ✅ |
| **Max Size** | 1536×512 | 1024² | 1792×1024 | 1024² | 1024² |
| **Privacy** | Cloud | Cloud | Cloud | Cloud | ✅ High |

## 📞 Getting Help

- **Setup Issues**: See branch-specific SETUP.md files
- **API Errors**: Check UPDATE_*_2026.md for migration guides
- **Examples**: Run scripts in `_output/examples/`
- **Costs**: Check pricing sections in README files

---

**Summary**: 8 branches, 3 cloud providers (Replicate/Azure/AWS), 2 time periods (2023 stable / 2026 modern), 1 local option. Pick based on your needs!

**Recommended**: Start with **replicate-2023** (free tier) for testing, then choose based on requirements.
