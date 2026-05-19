# 🟢 Text-to-Image using Replicate (Free Tier Available!)

> **Branch**: `replicate-2023`  
> **Focus**: Small SaaS with **free tier** (vs giant enterprise SaaS)  
> **Hardware**: No GPU or high-end hardware needed!

Generate professional images using **Replicate** - a **small SaaS** with free tier (unlike giant enterprise SaaS like Azure/AWS).

## 🎯 What is Replicate?

**Replicate** is a **SaaS** (Software-as-a-Service) platform for running AI models via API.

✅ **SaaS with Free Tier** - $5-10 in free credits to start!  
✅ **Simple Setup** - Just API token, no complex provisioning  
✅ **Small SaaS** - Developer-focused (not giant enterprise like AWS/Azure)  
✅ **Multiple Models** - SDXL, SD 1.5, and many more  
✅ **No GPU Needed** - Runs in cloud  
✅ **Pay-per-use** - No monthly fees, only pay for what you generate  

## 🆚 Small SaaS vs Giant SaaS

**All three are SaaS** - the difference is size and free tier!

| Aspect | Replicate (Small SaaS) | Azure/AWS (Giant SaaS) |
|--------|------------------|-----------|
| **Free Tier** | ✅ $5-10 credits (~200-500 images!) | ❌ None |
| **Setup** | ⭐⭐⭐⭐⭐ Just API token | ⭐⭐ Complex provisioning |
| **Company** | Small, developer-focused | Giant enterprises |
| **Models** | Many (easy to switch) | Limited selection |
| **Documentation** | Developer-friendly | Enterprise-focused |
| **Billing** | Simple pay-per-use | Complex pricing tiers |
| **Getting Started** | 5 minutes | 15-30 minutes |

**Perfect for**: Developers, hobbyists, small projects, trying AI without commitment!

## 🚀 Quick Start (5 Minutes!)

### 1. Get Free API Token

```bash
# 1. Sign up (2 minutes)
# Go to: https://replicate.com/
# Sign up with GitHub/Google/Email

# 2. Get token (1 minute)
# Go to: https://replicate.com/account/api-tokens
# Copy your token (starts with r8_...)
```

### 2. Set Up Environment

```bash
# Set your token
export REPLICATE_API_TOKEN="r8_your_token_here"

# Or save to .env file
echo "REPLICATE_API_TOKEN=r8_your_token_here" > .env
```

### 3. Install & Generate!

```bash
# Install (lightweight - just ~20MB!)
pip install -r requirements.txt

# Generate your first image!
python generate_replicate.py "a beautiful sunset over mountains"
```

**That's it!** 🎉 Your image is saved as `replicate_output.png`

## 💻 Usage Examples

### Basic Generation

```bash
# Simple prompt
python generate_replicate.py "a cute robot waving hello"

# Custom filename
python generate_replicate.py "a dragon" --output dragon.png

# With negative prompt
python generate_replicate.py "portrait" --negative "blurry, low quality"
```

### Advanced Options

```bash
# High quality
python generate_replicate.py "detailed landscape" --steps 50 --cfg-scale 9.0

# Generate 4 variations at once
python generate_replicate.py "abstract art" --num-outputs 4

# Custom resolution
python generate_replicate.py "banner" --width 1536 --height 512

# Reproducible (same seed = same image)
python generate_replicate.py "test" --seed 12345
```

### Choose Model

```bash
# SDXL (best quality, 1024×1024)
python generate_replicate.py "portrait" --model sdxl

# SD 1.5 (faster, 512×512)
python generate_replicate.py "quick test" --model sd15 --width 512 --height 512

# List all models
python generate_replicate.py --list-models
```

## 🎨 Python Integration

### Basic Usage

```python
from generate_replicate import ReplicateImageGenerator

# Initialize
generator = ReplicateImageGenerator()

# Generate
images = generator.generate_image(
    prompt="a majestic lion in savanna",
    width=1024,
    height=1024
)

# Save
images[0].save("lion.png")
```

### Multiple Variations

```python
# Generate 4 variations
images = generator.generate_image(
    prompt="fantasy character design",
    negative_prompt="blurry, low quality",
    num_outputs=4,
    num_inference_steps=40,
    guidance_scale=8.0,
    seed=12345
)

# Save all
for i, img in enumerate(images, 1):
    img.save(f"character_{i}.png")
```

### Batch Processing

```python
prompts = [
    "serene mountain landscape",
    "futuristic city skyline",
    "abstract geometric art"
]

generator = ReplicateImageGenerator()

for i, prompt in enumerate(prompts):
    images = generator.generate_image(prompt)
    images[0].save(f"batch_{i+1}.png")
```

## 💰 Pricing

### Free Tier (October 2023)
- **Credits**: $5-10 free credits
- **Images**: ~200-500 SDXL images (1024×1024)
- **Great for**: Testing, small projects, learning

### After Free Credits
| Model | Resolution | Cost/Image | 100 Images |
|-------|-----------|-----------|------------|
| **SDXL** | 1024×1024 | ~$0.02 | ~$2.00 |
| **SDXL** | 512×512 | ~$0.01 | ~$1.00 |
| **SD 1.5** | 512×512 | ~$0.005 | ~$0.50 |

**Example costs**:
- **Hobby** (10/day): ~$6/month
- **Small project** (50/day): ~$30/month
- **Professional** (200/day): ~$120/month

💡 **Tip**: Use SD 1.5 for drafts, SDXL for finals!

## 📋 Available Models

### Stable Diffusion XL (SDXL)
```bash
python generate_replicate.py "prompt" --model sdxl
```
- **Quality**: ⭐⭐⭐⭐⭐ Excellent
- **Resolution**: 1024×1024 native
- **Speed**: 10-20 seconds
- **Cost**: ~$0.02/image

### Stable Diffusion 1.5 (SD15)
```bash
python generate_replicate.py "prompt" --model sd15
```
- **Quality**: ⭐⭐⭐⭐ Very Good
- **Resolution**: 512×512 native
- **Speed**: 5-10 seconds
- **Cost**: ~$0.005/image

## 📊 Comparison Table

| Feature | Replicate | Azure | AWS | Local GPU |
|---------|-----------|-------|-----|-----------|
| **Free Tier** | ✅ $5-10 | ❌ No | ❌ No | ✅ Free |
| **Setup Time** | 5 min | 15 min | 20 min | 1-2 hours |
| **Install Size** | 20MB | 50MB | 80MB | 5GB+ |
| **GPU Required** | ❌ No | ❌ No | ❌ No | ✅ Yes (6GB+) |
| **Company Type** | Small | Giant | Giant | N/A |
| **Cost/Image** | $0.02 | $0.018 | $0.02 | Free |
| **Models Available** | Many | Few | Few | Many |
| **Developer Experience** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Documentation** | Excellent | Good | Complex | Varies |

**Choose Replicate if**:
- ✅ You want a **SaaS with free tier**
- ✅ You prefer simple setup
- ✅ You want smaller SaaS vs giant enterprise
- ✅ You want to try different models easily
- ✅ You're a developer/hobbyist

**Choose Azure/AWS if**:
- You already use their cloud
- You need enterprise SLA
- You have high volume (>10k images/month)

**Choose Local if**:
- You need privacy
- You have very high volume
- You already own a GPU

## 🎓 Example Use Cases

### Product Photography
```bash
python generate_replicate.py \
  "modern smartwatch on marble, product photo, professional lighting" \
  --model sdxl --steps 40
```

### Marketing Materials
```bash
python generate_replicate.py \
  "happy diverse team in modern office, cinematic" \
  --width 1024 --height 1024
```

### Game Assets
```bash
python generate_replicate.py \
  "fantasy sword with glowing runes, game asset" \
  --negative "background, text"
```

### Concept Art
```bash
python generate_replicate.py \
  "futuristic vehicle design, technical drawing" \
  --cfg-scale 9.0 --steps 50
```

## 🔧 Advanced Features

### Reproducible Generation
```bash
# Use same seed for identical results
python generate_replicate.py "test prompt" --seed 42
python generate_replicate.py "test prompt" --seed 42  # Same image!
```

### Batch with Error Handling
```python
import time

def generate_with_retry(generator, prompt, max_retries=3):
    for attempt in range(max_retries):
        try:
            return generator.generate_image(prompt)
        except Exception as e:
            if "rate limit" in str(e).lower() and attempt < max_retries - 1:
                wait = (attempt + 1) * 10
                print(f"Rate limited, waiting {wait}s...")
                time.sleep(wait)
            else:
                raise
```

### Cost Optimization
```python
# Use SD 1.5 for drafts (5x cheaper!)
generator = ReplicateImageGenerator()

# Draft pass
draft = generator.generate_image(
    prompt="my concept",
    model="sd15",
    num_inference_steps=20  # Faster
)

# Final pass with SDXL
final = generator.generate_image(
    prompt="my concept",
    model="sdxl",
    num_inference_steps=50  # Quality
)
```

## 🆘 Troubleshooting

### "API token required"
```bash
# Set the token
export REPLICATE_API_TOKEN="r8_your_token_here"

# Or create .env file
echo "REPLICATE_API_TOKEN=r8_your_token_here" > .env
```

### "Insufficient credits"
→ Go to https://replicate.com/account/billing  
→ Add payment method  
→ Or wait for free tier renewal

### "Rate limit exceeded"
→ Wait 60 seconds  
→ Or reduce generation frequency  
→ Contact Replicate for higher limits

### Slow generation
→ Normal: 10-30 seconds for SDXL  
→ Try SD 1.5 for faster results  
→ Reduce `--steps` parameter

## 📚 Documentation

**This Branch**:
- [REPLICATE_SETUP.md](REPLICATE_SETUP.md) - Complete setup guide
- [generate_replicate.py](generate_replicate.py) - Main script
- [requirements.txt](requirements.txt) - Dependencies

**Official Replicate**:
- Docs: https://replicate.com/docs
- Python Client: https://github.com/replicate/replicate-python
- Pricing: https://replicate.com/pricing
- Model Gallery: https://replicate.com/explore

## 🔄 Other Branches

```bash
# Replicate - Free tier (this branch)
git checkout replicate-2023

# AWS Bedrock - Enterprise, no free tier
git checkout aws-bedrock-2023

# Azure OpenAI - Enterprise, no free tier
git checkout azure-2023

# Local GPU - Free but needs GPU
git checkout local-model-2023
```

## 🎉 Why This Branch is Special

### ✅ Advantages
1. **Free credits** - Try before you pay!
2. **Simple** - No complex cloud setup
3. **Developer-friendly** - Great docs, simple API
4. **Not vendor lock-in** - Small company, easy to switch
5. **Multiple models** - SDXL, SD 1.5, and more

### ⚠️ Limitations
1. Free credits eventually expire
2. Less enterprise features than Azure/AWS
3. May have rate limits on free tier
4. Pricing can add up at very high volume

## 🏁 Next Steps

1. ✅ Read [REPLICATE_SETUP.md](REPLICATE_SETUP.md)
2. ✅ Sign up at https://replicate.com/
3. ✅ Get your API token
4. ✅ Install dependencies
5. ✅ Generate your first image!
6. ✅ Explore different models and parameters

---

**Ready to start?**

```bash
# Get free account
# 👉 https://replicate.com/

# Set token
export REPLICATE_API_TOKEN="r8_your_token_here"

# Install
pip install -r requirements.txt

# Generate!
python generate_replicate.py "your creative prompt here"
```

🎨 **Happy generating with free tier!**

---

## 💡 Pro Tips

1. **Use free credits wisely**: Start with SD 1.5 for testing, SDXL for finals
2. **Optimize prompts**: Good prompts = fewer retries = lower cost
3. **Set billing alerts**: Monitor usage in Replicate dashboard
4. **Batch process**: Generate multiple images efficiently
5. **Use seeds**: Lock in good results with reproducible seeds

**Perfect for**: Indie developers, students, hobbyists, small businesses, anyone who wants to try AI without giant tech commitment! 🚀
