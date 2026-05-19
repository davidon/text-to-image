# 🌳 Branch Guide: Choose Your Approach

This repository has **3 branches** for different use cases. Choose the right one for your needs!

## 📊 Quick Comparison

| Branch | Hardware | Setup | Cost | Best For |
|--------|----------|-------|------|----------|
| **saas-azure-2023** ⭐ | None | 10 min | $0.02/img | No GPU, enterprise |
| **legacy-2023** | 4GB GPU | 1 hour | Free* | Learning, stable |
| **master** | 6GB GPU | 1 hour | Free* | Latest features |

*Free after GPU hardware purchase

---

## Branch 1: `saas-azure-2023` ⭐ (RECOMMENDED for Most Users)

**💻 Hardware Required**: NONE!

### What It Is
Cloud-based image generation using **Azure OpenAI Service (DALL-E 2)**. No GPU, no downloads, no local processing.

### Key Features
- ✅ **Zero Hardware** - Works on any computer
- ✅ **Fast Setup** - 10 minutes to first image
- ✅ **Enterprise-Grade** - SLA-backed by Microsoft
- ✅ **Pay-As-You-Go** - Only pay for what you use
- ✅ **$200 Free** - New Azure accounts

### Technology Stack
```
- Azure OpenAI Service (DALL-E 2)
- API-only (50MB install vs 5GB local)
- Python 3.8+
- Internet connection required
```

### Pricing
- **256×256**: $0.016 per image
- **512×512**: $0.018 per image
- **1024×1024**: $0.020 per image

**Example**: 100 images @ 512px = $1.80

### When to Choose This
- ✅ You don't have a GPU
- ✅ You need enterprise features (SLA, compliance)
- ✅ You want the fastest setup
- ✅ You generate < 1000 images/month
- ✅ You prefer cloud services

### Quick Start
```bash
git checkout saas-azure-2023
pip install -r requirements.txt  # Only 50MB!
export AZURE_OPENAI_KEY="your-key"
export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"
python generate_azure.py "a beautiful sunset"
```

**Documentation**: [README_SAAS.md](README_SAAS.md), [AZURE_SETUP.md](AZURE_SETUP.md)

---

## Branch 2: `legacy-2023` (Best for Stability)

**💻 Hardware Required**: NVIDIA GPU with 4GB+ VRAM

### What It Is
Local image generation using **Stable Diffusion 1.5** with locked October 2023 dependencies for maximum stability.

### Key Features
- ✅ **Lower Requirements** - Runs on 4GB VRAM (GTX 1060)
- ✅ **Maximum Stability** - Locked versions, no surprises
- ✅ **Proven** - 18+ months of production use
- ✅ **Unlimited** - Generate as many as you want
- ✅ **Private** - All processing local
- ✅ **Offline** - Works without internet (after setup)

### Technology Stack
```
- Stable Diffusion v1.5 (most stable)
- PyTorch 2.0.1
- Diffusers 0.21.4
- Gradio 3.50.2
- Python 3.8-3.10
```

### Pricing
- **Setup**: Free
- **Per Image**: Free (electricity only)
- **Hardware**: GTX 1060 6GB (~$200 used)

### When to Choose This
- ✅ You have an NVIDIA GPU (4GB+)
- ✅ You need unlimited generation
- ✅ You want maximum stability
- ✅ You're learning or teaching
- ✅ You need reproducible results
- ✅ Privacy is important

### Quick Start
```bash
git checkout legacy-2023
pip install -r requirements.txt  # ~5GB download
python test_installation.py
python generate_local.py "a beautiful sunset"
# or
python gradio_ui.py  # Web interface
```

**Documentation**: [LEGACY_2023.md](LEGACY_2023.md), [BRANCH_COMPARISON.md](BRANCH_COMPARISON.md)

---

## Branch 3: `master` (Latest Features)

**💻 Hardware Required**: NVIDIA GPU with 6GB+ VRAM

### What It Is
Local generation with **latest models** and **newest features**. Rolling updates.

### Key Features
- ✅ **Latest Models** - SD 2.1, SDXL support
- ✅ **New Features** - Latest optimizations
- ✅ **Gradio 4.x** - Modern web UI
- ✅ **Best Quality** - Cutting-edge results
- ✅ **Unlimited** - Generate freely
- ✅ **Private** - Local processing

### Technology Stack
```
- Stable Diffusion 2.1 (default)
- PyTorch 2.0+
- Diffusers 0.27+
- Gradio 4.x
- Python 3.9-3.11
```

### Pricing
- **Setup**: Free
- **Per Image**: Free
- **Hardware**: RTX 2060+ recommended (~$300+)

### When to Choose This
- ✅ You have powerful GPU (6GB+)
- ✅ You want latest features
- ✅ You can handle updates
- ✅ You want best quality
- ✅ You're experimenting

### Quick Start
```bash
git checkout master
pip install -r requirements.txt
python test_installation.py
python generate_local.py "a beautiful sunset"
```

**Documentation**: [README.md](README.md)

---

## 🎯 Decision Tree

```
Do you have an NVIDIA GPU?
│
├─ NO → Use saas-azure-2023 (Azure)
│        ✓ Works on any computer
│        ✓ 10 min setup
│        ✓ ~$0.02 per image
│
└─ YES → How much VRAM?
         │
         ├─ 4-5GB → Use legacy-2023
         │          ✓ SD 1.5 (lighter)
         │          ✓ Maximum stability
         │          ✓ Free generation
         │
         ├─ 6-7GB → Choose:
         │          • legacy-2023 (stability)
         │          • master (latest features)
         │
         └─ 8GB+ → Use master
                   ✓ Best quality
                   ✓ Latest features
                   ✓ SDXL support
```

---

## 🔄 Switching Branches

```bash
# View all branches
git branch -a

# Switch to SaaS (no GPU)
git checkout saas-azure-2023

# Switch to stable local
git checkout legacy-2023

# Switch to latest local
git checkout master

# See what changed
git diff legacy-2023 saas-azure-2023
```

---

## 📊 Detailed Comparison

### Installation Size

| Branch | Install Size | Model Size | Total |
|--------|-------------|------------|-------|
| saas-azure-2023 | 50MB | 0MB | **50MB** |
| legacy-2023 | 1GB | 4GB | **5GB** |
| master | 1.2GB | 5GB | **6.2GB** |

### Generation Speed

| Branch | Time (512px) | Hardware |
|--------|-------------|----------|
| saas-azure-2023 | 15-30 sec | Cloud |
| legacy-2023 | 5-8 sec | RTX 3060 |
| master | 5-10 sec | RTX 3060 |

### Cost Analysis (100 images/month)

| Branch | Hardware | Cloud | Total |
|--------|----------|-------|-------|
| saas-azure-2023 | $0 | $1.80 | **$1.80/mo** |
| legacy-2023 | $200 once | $0 | **Free** |
| master | $300 once | $0 | **Free** |

**Break-even point**: ~110 months (9 years)

---

## 🏆 Recommendations

### For Individuals
→ **saas-azure-2023** if no GPU  
→ **legacy-2023** if you have GPU

### For Businesses
→ **saas-azure-2023** for SLA + compliance  
→ **legacy-2023** for high volume (>10k images)

### For Learning
→ **legacy-2023** for hands-on ML experience  
→ **saas-azure-2023** for quick prototyping

### For Production
→ **saas-azure-2023** for small scale  
→ **legacy-2023** for large scale  
→ Both (hybrid) for redundancy

---

## 📚 Documentation by Branch

### saas-azure-2023
- [README_SAAS.md](README_SAAS.md) - Overview
- [AZURE_SETUP.md](AZURE_SETUP.md) - Setup guide
- [generate_azure.py](generate_azure.py) - Main script

### legacy-2023
- [LEGACY_2023.md](LEGACY_2023.md) - Why legacy?
- [BRANCH_COMPARISON.md](BRANCH_COMPARISON.md) - vs modern
- [README.md](README.md) - Full docs

### master
- [README.md](README.md) - Complete guide
- [COMPARISON.md](COMPARISON.md) - Options
- [QUICKSTART.md](QUICKSTART.md) - Quick ref

---

## 🤔 Still Unsure?

### Try This Test:

1. **Do you have a gaming PC or workstation?**
   - Yes → Check GPU VRAM (`nvidia-smi`)
     - 4GB+ → Try `legacy-2023`
     - 6GB+ → Try `master`
   - No → Use `saas-azure-2023`

2. **How many images do you need?**
   - < 100/month → `saas-azure-2023` ($2/mo)
   - 100-1000/month → Either works
   - > 1000/month → Local (free)

3. **What's your priority?**
   - Speed of setup → `saas-azure-2023`
   - Speed of generation → Local branches
   - Cost → Local (after hardware)
   - Simplicity → `saas-azure-2023`
   - Control → Local branches

---

## 💡 Pro Tip: Hybrid Approach

Use **both**:

```bash
# Quick experiments (no GPU needed)
git checkout saas-azure-2023
python generate_azure.py "test idea"

# Production generation (unlimited)
git checkout legacy-2023
python batch_generate.py prompts.txt
```

---

**Need Help Choosing?** See documentation in each branch or open an issue.
