# 🔷 Text-to-Image Generation using SaaS APIs (No GPU Required)

> **Branch**: `saas-azure-2023`  
> **Focus**: Cloud-based generation using Azure OpenAI Service (DALL-E 2)  
> **Hardware**: No GPU or high-end hardware needed!

Generate professional images using **Microsoft Azure OpenAI Service** - a fully managed, enterprise-grade SaaS solution. Perfect for users without local GPU hardware.

## 🎯 What This Branch Offers

✅ **Zero Hardware Requirements** - No GPU, no downloads, no local processing  
✅ **Azure OpenAI Service** - Enterprise-grade DALL-E 2 access  
✅ **Fast Setup** - 10 minutes from signup to first image  
✅ **Pay-As-You-Go** - $0.016-0.020 per image  
✅ **$200 Free Credits** - New Azure accounts get free trial  
✅ **October 2023 Stable** - Production-ready API version  

## 🚀 Quick Start (5 Minutes)

### 1. Install Dependencies

```bash
# Lightweight - only API clients, no ML libraries!
pip install -r requirements.txt
```

**Total Install Size**: ~50MB (vs 5GB+ for local models!)

### 2. Set Up Azure

```bash
# Get your credentials from Azure Portal
export AZURE_OPENAI_KEY="your-api-key"
export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"
```

See [AZURE_SETUP.md](AZURE_SETUP.md) for detailed setup guide.

### 3. Generate Your First Image

```bash
python generate_azure.py "a beautiful sunset over mountains"
```

That's it! Image saves as `azure_output.png`

## 💻 Usage Examples

### Basic Generation

```bash
# Simple prompt
python generate_azure.py "a cute robot waving hello"

# High resolution
python generate_azure.py "a cyberpunk city at night" --size 1024x1024

# Multiple variations
python generate_azure.py "abstract art" --count 3

# Custom output
python generate_azure.py "landscape" --output my_image.png
```

### Python Integration

```python
from generate_azure import AzureOpenAIImageGenerator

# Initialize (reads env vars automatically)
generator = AzureOpenAIImageGenerator()

# Generate
image = generator.generate_image(
    prompt="a majestic lion in the savanna",
    size="1024x1024"
)

# Save
image.save("lion.png")
```

## 📦 System Requirements

### Minimum
- **GPU**: Not required! ✅
- **RAM**: 1GB (just for Python)
- **Disk**: 100MB (no model storage!)
- **Internet**: Required (API calls)
- **Python**: 3.8+

### Cost
- **Setup**: Free ($200 Azure credits for new accounts)
- **Per Image**: $0.016 (256px) to $0.020 (1024px)
- **Example**: 100 images @ 512px = $1.80

## 🆚 Comparison: SaaS vs Local

| Aspect | Azure SaaS (This Branch) | Local GPU (Other Branches) |
|--------|-------------------------|---------------------------|
| **GPU Required** | ❌ No | ✅ Yes (6GB+ VRAM) |
| **Setup Time** | 10 minutes | 1-2 hours |
| **Install Size** | 50MB | 5GB+ |
| **Cost** | $0.018/image | Free (after hardware) |
| **Speed** | 15-30 seconds | 5-10 seconds |
| **Quality** | DALL-E 2 (excellent) | SD 1.5/2.1 (excellent) |
| **Scalability** | Unlimited | Limited by GPU |
| **Maintenance** | None | Updates, drivers, etc. |
| **Best For** | No GPU, enterprise | Privacy, high volume |

## 🔷 Why Azure OpenAI Service?

### Enterprise-Grade
- **SLA-Backed**: 99.9% uptime guarantee
- **Compliance**: SOC 2, HIPAA, ISO 27001 certified
- **Security**: Azure's enterprise security
- **Support**: Microsoft support available

### Developer-Friendly
- **Simple API**: RESTful, well-documented
- **Stable**: October 2023 API was production-ready
- **Integrated**: Works with Azure ecosystem
- **SDKs**: Official Python, .NET, JavaScript SDKs

### Cost-Effective for Small Scale
- **No Hardware Cost**: No GPU purchase needed
- **Free Trial**: $200 credit (30 days)
- **Pay-As-You-Go**: Only pay for what you use
- **Predictable**: Fixed price per image

## 📚 Documentation

- **[AZURE_SETUP.md](AZURE_SETUP.md)** - Complete Azure setup guide
- **[generate_azure.py](generate_azure.py)** - Main generation script
- **[requirements.txt](requirements.txt)** - Lightweight dependencies

## 🎨 Example Use Cases

### Personal Projects
```bash
# Generate artwork for blog posts
python generate_azure.py "minimalist tech illustration" --size 1024x1024

# Create social media content
python generate_azure.py "instagram-worthy latte art" --count 3
```

### Business Applications
```bash
# Product visualization
python generate_azure.py "modern smartwatch on marble surface, product photography"

# Marketing materials
python generate_azure.py "professional office meeting, diverse team" --size 1024x1024
```

### Creative Exploration
```bash
# Art generation
python generate_azure.py "surreal landscape in the style of Salvador Dali"

# Concept art
python generate_azure.py "futuristic city with flying cars, cyberpunk aesthetic"
```

## 🔧 Advanced Features

### Batch Generation Script

```python
#!/usr/bin/env python3
from generate_azure import AzureOpenAIImageGenerator

prompts = [
    "a serene mountain landscape",
    "a futuristic city skyline",
    "abstract geometric patterns"
]

generator = AzureOpenAIImageGenerator()

for i, prompt in enumerate(prompts):
    image = generator.generate_image(prompt, size="512x512")
    image.save(f"batch_{i+1}.png")
    print(f"Generated {i+1}/{len(prompts)}")
```

### Error Handling

```python
import time

def generate_with_retry(generator, prompt, max_retries=3):
    for attempt in range(max_retries):
        try:
            return generator.generate_image(prompt)
        except Exception as e:
            if "rate limit" in str(e).lower() and attempt < max_retries - 1:
                wait_time = (attempt + 1) * 10
                print(f"Rate limited, waiting {wait_time}s...")
                time.sleep(wait_time)
            else:
                raise
```

## 💰 Pricing Calculator

**October 2023 Azure OpenAI Pricing:**

| Usage | Size | Cost |
|-------|------|------|
| 10 images/day | 512×512 | $5.40/month |
| 50 images/day | 512×512 | $27.00/month |
| 100 images/day | 512×512 | $54.00/month |
| 10 images/day | 1024×1024 | $6.00/month |

**New Account**: $200 credit = ~11,000 images @ 512×512!

## 🚧 Limitations

### Content Policy
- No violent, adult, or hateful content
- Public figures may be restricted
- Copyrighted characters not allowed

### Technical Limits
- Max 10 images per request
- Rate limits vary by subscription
- Image sizes: 256, 512, or 1024 only

### Quality Considerations
- DALL-E 2 style (different from Stable Diffusion)
- Text rendering can be inconsistent
- Some prompts may require iteration

## 🔄 Switching Branches

This repository has multiple branches for different approaches:

```bash
# SaaS API (this branch) - No GPU needed
git checkout saas-azure-2023

# Legacy 2023 - Local GPU with stable tech
git checkout legacy-2023

# Modern - Latest local features
git checkout master
```

## 🆘 Troubleshooting

### "Access Denied" Error
→ Apply for Azure OpenAI access at https://aka.ms/oai/access  
→ Approval takes 1-3 business days

### "Deployment Not Found"
→ Check deployment name in Azure OpenAI Studio  
→ Ensure deployment is active and matches `--deployment` parameter

### "Rate Limit Exceeded"
→ Wait 60 seconds and retry  
→ Implement exponential backoff  
→ Check your quota in Azure Portal

### Slow Generation
→ Normal! Azure processes take 15-30 seconds  
→ Consider batch requests for multiple images  
→ Use 512×512 for faster results vs 1024×1024

## 🎓 Next Steps

1. ✅ Read [AZURE_SETUP.md](AZURE_SETUP.md) for detailed setup
2. ✅ Get Azure OpenAI access approved
3. ✅ Deploy DALL-E 2 model in Azure
4. ✅ Try your first generation
5. ✅ Explore prompt engineering techniques

## 🤝 Contributing

This branch focuses on SaaS API implementations. To add more providers:

1. Create `generate_[provider].py` (e.g., `generate_aws.py`)
2. Update `requirements.txt` with provider SDK
3. Add `[PROVIDER]_SETUP.md` documentation
4. Keep it simple - no local models!

## 📝 License

MIT License - Use freely for personal and commercial projects.

---

**Perfect for**: Individuals without GPU, businesses needing SLA, developers wanting simplicity

**Not perfect for**: High-volume usage (>1000 images/day), offline usage, privacy-critical applications

For local GPU generation, see the `legacy-2023` or `master` branches.
