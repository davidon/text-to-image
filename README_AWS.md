# 🟧 Text-to-Image Generation using AWS Bedrock (No GPU Required)

> **Branch**: `aws-bedrock-2023`  
> **Focus**: Cloud-based generation using AWS Bedrock (Stable Diffusion XL)  
> **Hardware**: No GPU or high-end hardware needed!

Generate professional images using **AWS Bedrock** with **Stable Diffusion XL** - a fully managed, enterprise-grade SaaS solution through Amazon Web Services.

## 🎯 What This Branch Offers

✅ **Zero Hardware Requirements** - No GPU, no downloads, no local processing  
✅ **AWS Bedrock** - Enterprise-grade Stable Diffusion XL access  
✅ **Fast Setup** - 15 minutes from signup to first image  
✅ **Stable Diffusion XL** - High-quality 1024×1024 images  
✅ **12 Style Presets** - Photographic, cinematic, anime, and more  
✅ **October 2023 Stable** - Production-ready API  
✅ **AWS Integration** - Works seamlessly with AWS ecosystem  

## 🚀 Quick Start (10 Minutes)

### 1. Install Dependencies

```bash
# Lightweight - just AWS SDK and image libraries!
pip install -r requirements.txt
```

**Total Install Size**: ~80MB (vs 5GB+ for local models!)

### 2. Set Up AWS

```bash
# Configure AWS credentials (one-time setup)
aws configure

# You'll enter:
# - AWS Access Key ID
# - AWS Secret Access Key
# - Default region: us-east-1
# - Output format: json
```

See [AWS_BEDROCK_SETUP.md](AWS_BEDROCK_SETUP.md) for detailed setup guide.

### 3. Enable Bedrock Access

1. Go to: https://console.aws.amazon.com/bedrock/
2. Click "Model access"
3. Request access to "Stable Diffusion XL"
4. Wait for approval (usually instant)

### 4. Generate Your First Image

```bash
python generate_bedrock.py "a beautiful sunset over mountains"
```

That's it! Image saves as `bedrock_output.png`

## 💻 Usage Examples

### Basic Generation

```bash
# Simple prompt
python generate_bedrock.py "a cute robot waving hello"

# High resolution (SDXL native)
python generate_bedrock.py "a cyberpunk city at night" --width 1024 --height 1024

# With style preset
python generate_bedrock.py "a dragon" --style fantasy-art

# With negative prompt
python generate_bedrock.py "portrait" --negative "blurry, low quality"
```

### Advanced Options

```bash
# Full control
python generate_bedrock.py "a wizard casting spells" \
  --width 1024 \
  --height 1024 \
  --steps 50 \
  --cfg-scale 9.0 \
  --style cinematic \
  --seed 12345 \
  --output wizard.png

# Different AWS region
python generate_bedrock.py "landscape" --region us-west-2

# Use specific AWS profile
python generate_bedrock.py "test" --profile my-aws-profile
```

### Python Integration

```python
from generate_bedrock import AWSBedrockImageGenerator

# Initialize (uses AWS credentials automatically)
generator = AWSBedrockImageGenerator(region_name="us-east-1")

# Generate with style
image = generator.generate_image(
    prompt="a majestic lion in the savanna",
    width=1024,
    height=1024,
    style_preset="photographic",
    cfg_scale=7.5
)

# Save
image.save("lion.png")
```

## 🎨 Style Presets

**Stable Diffusion XL supports 12 built-in styles:**

```bash
# Realistic photography
python generate_bedrock.py "a portrait" --style photographic

# Movie/film look
python generate_bedrock.py "action scene" --style cinematic

# Japanese animation
python generate_bedrock.py "character design" --style anime

# Fantasy illustration
python generate_bedrock.py "magical forest" --style fantasy-art

# 3D rendered
python generate_bedrock.py "product" --style 3d-model

# Cyberpunk aesthetic
python generate_bedrock.py "city" --style neon-punk
```

**All Styles**: photographic, digital-art, cinematic, anime, comic-book, fantasy-art, line-art, origami, 3d-model, analog-film, neon-punk, isometric

## 📦 System Requirements

### Minimum
- **GPU**: Not required! ✅
- **RAM**: 1GB (just for Python)
- **Disk**: 100MB (no model storage!)
- **Internet**: Required (API calls)
- **AWS Account**: Free tier eligible

### Cost
- **Setup**: Free
- **Per Image**: $0.018 (512px) to $0.040 (1024px)
- **Example**: 100 images @ 1024px = $4.00

## 🆚 Comparison: AWS vs Azure vs Local

| Aspect | AWS Bedrock (This) | Azure OpenAI | Local GPU |
|--------|-------------------|--------------|-----------|
| **Model** | Stable Diffusion XL | DALL-E 2 | SD 1.5/2.1 |
| **GPU Required** | ❌ No | ❌ No | ✅ Yes (6GB+) |
| **Setup Time** | 15 minutes | 10 minutes | 1-2 hours |
| **Install Size** | 80MB | 50MB | 5GB+ |
| **Cost/Image** | $0.018-0.040 | $0.016-0.020 | Free |
| **Max Resolution** | 1024×1024 | 1024×1024 | 1024×1024 |
| **Style Presets** | ✅ 12 styles | ❌ No | Limited |
| **Speed** | 15-30 seconds | 15-30 seconds | 5-10 seconds |
| **Quality** | SDXL (excellent) | DALL-E 2 (excellent) | SD (excellent) |
| **Best For** | AWS users, style control | Azure users, simplicity | High volume, privacy |

## 🔷 Why AWS Bedrock?

### For AWS Users
- **Seamless Integration** with S3, Lambda, EC2
- **IAM Permissions** for enterprise security
- **CloudWatch Monitoring** built-in
- **VPC Support** for private networking

### For Developers
- **Stable Diffusion XL** - Latest high-quality model
- **Style Presets** - 12 built-in art styles
- **More Control** - CFG scale, steps, seed control
- **boto3 SDK** - Standard AWS Python library

### For Enterprises
- **AWS SLA** - 99.9% uptime guarantee
- **Compliance** - SOC2, HIPAA, ISO certifications
- **Cost Management** - AWS billing and budgets
- **Support** - AWS Enterprise support available

## 📚 Documentation

- **[AWS_BEDROCK_SETUP.md](AWS_BEDROCK_SETUP.md)** - Complete setup guide
- **[generate_bedrock.py](generate_bedrock.py)** - Main generation script
- **[requirements.txt](requirements.txt)** - Lightweight dependencies

## 🎯 Example Use Cases

### Product Visualization
```bash
python generate_bedrock.py "modern smartwatch on marble, product photo" \
  --style photographic --width 1024 --height 1024
```

### Marketing Materials
```bash
python generate_bedrock.py "happy diverse team in modern office" \
  --style cinematic --cfg-scale 8.0
```

### Game Assets
```bash
python generate_bedrock.py "fantasy sword with glowing runes" \
  --style fantasy-art --steps 40
```

### Concept Art
```bash
python generate_bedrock.py "futuristic vehicle design" \
  --style 3d-model --cfg-scale 9.0
```

## 🔧 Advanced Features

### Reproducible Generation

```bash
# Generate with seed
python generate_bedrock.py "test" --seed 12345

# Use the same seed again for identical result
python generate_bedrock.py "test" --seed 12345
```

### Batch Processing

```python
#!/usr/bin/env python3
from generate_bedrock import AWSBedrockImageGenerator

prompts = [
    "a serene mountain landscape",
    "a futuristic city skyline",
    "abstract geometric patterns"
]

generator = AWSBedrockImageGenerator()

for i, prompt in enumerate(prompts):
    image = generator.generate_image(
        prompt=prompt,
        width=1024,
        height=1024,
        style_preset="digital-art"
    )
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
            if "Throttling" in str(e) and attempt < max_retries - 1:
                wait = (attempt + 1) * 10
                print(f"Rate limited, waiting {wait}s...")
                time.sleep(wait)
            else:
                raise
```

## 💰 Pricing Calculator

**AWS Bedrock SDXL Pricing (October 2023):**

| Usage | Resolution | Cost/Month |
|-------|-----------|------------|
| 10 images/day | 512×512 | ~$5.40 |
| 10 images/day | 1024×1024 | ~$12.00 |
| 50 images/day | 1024×1024 | ~$60.00 |
| 100 images/day | 1024×1024 | ~$120.00 |

**Compared to running local:**
- AWS: $12/month for 10 daily images
- Local: $0/month (after ~$300 GPU purchase)
- **Break-even**: ~25 months

## 🚧 Limitations

### AWS-Specific
- Requires AWS account and setup
- Not all regions support Bedrock
- Rate limits vary by account tier
- Costs can add up at scale

### Model Limitations
- Content policy (no NSFW)
- 1024×1024 max resolution
- 20-30 second generation time
- Text rendering can be inconsistent

## 🔄 Switching Branches

This repository has multiple branches for different approaches:

```bash
# AWS Bedrock (this branch) - SDXL, no GPU
git checkout aws-bedrock-2023

# Azure OpenAI - DALL-E 2, no GPU
git checkout azure-2023

# Local model - SD 1.5, needs 4GB+ GPU
git checkout local-model-2023

# Modern - Latest features, needs 6GB+ GPU
git checkout master
```

## 🆘 Troubleshooting

### "Access Denied"
→ Enable Bedrock: https://console.aws.amazon.com/bedrock/  
→ Request model access for Stable Diffusion XL  
→ Check IAM permissions include `bedrock:InvokeModel`

### "Model Not Found"
→ Verify you're in supported region (us-east-1, us-west-2, etc.)  
→ Check model access is approved in Bedrock console

### "Invalid Credentials"
→ Run: `aws configure`  
→ Verify credentials in `~/.aws/credentials`  
→ Test with: `aws sts get-caller-identity`

### "Throttling Exception"
→ Rate limits exceeded  
→ Wait 60 seconds and retry  
→ Contact AWS to increase quotas

## 🎓 Next Steps

1. ✅ Read [AWS_BEDROCK_SETUP.md](AWS_BEDROCK_SETUP.md) for detailed setup
2. ✅ Configure AWS credentials with `aws configure`
3. ✅ Enable Bedrock and request model access
4. ✅ Try your first generation
5. ✅ Explore style presets
6. ✅ Integrate into your application

## 🤝 Contributing

This branch focuses on AWS Bedrock SaaS implementation. Contributions welcome:

- Additional style examples
- Error handling improvements
- Documentation enhancements
- Integration examples (Lambda, S3, etc.)

## 📝 License

MIT License - Use freely for personal and commercial projects.

---

**Perfect for**: AWS users, enterprises needing SLA, developers wanting style presets

**Not perfect for**: High-volume usage (>10k images/month), offline usage, privacy-critical apps

For other cloud providers, see `azure-2023` branch.  
For local GPU generation, see `local-model-2023` or `master` branches.

---

## 🔍 Azure vs AWS - Tool Comparison

### Azure OpenAI Service
- **Tool**: DALL-E 2 (OpenAI's model)
- **Style**: Photorealistic, artistic diversity
- **Control**: Simpler, fewer parameters
- **Quality**: Excellent for creative/artistic

### AWS Bedrock  
- **Tool**: Stable Diffusion XL (Stability AI's model)
- **Style**: Versatile, 12 preset styles
- **Control**: Advanced (steps, CFG, seeds, styles)
- **Quality**: Excellent for controllable generation

Both are enterprise-grade SaaS solutions - choose based on your cloud preference!
