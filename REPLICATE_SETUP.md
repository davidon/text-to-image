# 🟢 Replicate Setup Guide

Complete guide to setting up and using **Replicate** for text-to-image generation (October 2023).

---

## What is Replicate?

**Replicate** is a **SaaS** (Software-as-a-Service) platform that makes it easy to run AI models via API.

- **Company**: Replicate, Inc. (small SaaS, developer-focused)
- **Free Tier**: ✅ $5-10 in free credits (October 2023)
- **Pricing**: Pay-per-use after free credits
- **Models**: Stable Diffusion, SDXL, and many more
- **Setup**: Simple - just API token, no complex resource provisioning

### Why Replicate?

✅ **SaaS with free tier** - Start with free credits  
✅ **Simple SaaS** - Just get API token and start  
✅ **Small SaaS** - Developer-friendly alternative to giant enterprise SaaS (AWS/Azure)  
✅ **Multiple models** - SDXL, SD 1.5, and more  
✅ **No GPU needed** - Runs in cloud  
✅ **Pay only for what you use** - No monthly fees  

---

## Step 1: Create Replicate Account

### 1.1 Sign Up

1. Go to: **https://replicate.com/**
2. Click **"Sign up"** in top right
3. Choose sign-up method:
   - GitHub (recommended for developers)
   - Google
   - Email

### 1.2 Verify Email

If you signed up with email:
1. Check your inbox
2. Click verification link
3. Return to Replicate

**Total time**: ~2 minutes

---

## Step 2: Get Your API Token

### 2.1 Access Account Settings

1. Log in to: https://replicate.com/
2. Click your profile icon (top right)
3. Select **"Account settings"**
4. Or go directly to: https://replicate.com/account/api-tokens

### 2.2 Create API Token

1. You should see a default token already created
2. Or click **"Create token"** for a new one
3. Give it a name (e.g., "text-to-image-generator")
4. Click **"Create"**

### 2.3 Copy Your Token

⚠️ **IMPORTANT**: Copy your token immediately! It looks like:

```
r8_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

Store it securely - you won't be able to see it again.

**Total time**: ~1 minute

---

## Step 3: Install Dependencies

### 3.1 Install Python Packages

```bash
cd /path/to/text-to-image
pip install -r requirements.txt
```

**What gets installed**:
- `replicate==0.15.4` - Replicate Python client
- `pillow==10.0.1` - Image processing
- `requests==2.31.0` - HTTP requests

**Total size**: ~20MB (very lightweight!)

**Total time**: ~1 minute

---

## Step 4: Configure Your Environment

### 4.1 Set Environment Variable

**Linux/macOS**:
```bash
export REPLICATE_API_TOKEN="r8_your_token_here"
```

**Or add to `~/.bashrc` or `~/.zshrc` for persistence**:
```bash
echo 'export REPLICATE_API_TOKEN="r8_your_token_here"' >> ~/.bashrc
source ~/.bashrc
```

**Windows (Command Prompt)**:
```cmd
set REPLICATE_API_TOKEN=r8_your_token_here
```

**Windows (PowerShell)**:
```powershell
$env:REPLICATE_API_TOKEN="r8_your_token_here"
```

### 4.2 Create .env File (Alternative)

```bash
cd /path/to/text-to-image
echo "REPLICATE_API_TOKEN=r8_your_token_here" > .env
```

Then in your Python code:
```python
from dotenv import load_dotenv
load_dotenv()
```

**Total time**: ~1 minute

---

## Step 5: Test Your Setup

### 5.1 Generate Your First Image

```bash
python generate_replicate.py "a beautiful sunset over mountains"
```

**Expected output**:
```
✓ Replicate API initialized

🎨 Generating with Replicate (SDXL)...
📝 Prompt: a beautiful sunset over mountains
📐 Size: 1024×1024
⚙️  Steps: 30, CFG: 7.5
📥 Downloading image 1/1...
✓ Image 1 ready: (1024, 1024)

✅ Image saved: replicate_output.png

🎉 Generation complete!
📊 Generated 1 image(s)
```

**Time**: 10-20 seconds

### 5.2 Verify the Image

```bash
# Linux
xdg-open replicate_output.png

# macOS
open replicate_output.png

# Windows
start replicate_output.png
```

✅ **Success!** You should see a beautiful AI-generated sunset!

---

## Usage Examples

### Basic Generation

```bash
# Simple prompt
python generate_replicate.py "a cute robot waving hello"

# Custom output filename
python generate_replicate.py "a dragon" --output dragon.png

# Negative prompt
python generate_replicate.py "portrait" --negative "blurry, low quality"
```

### Advanced Options

```bash
# High quality with more steps
python generate_replicate.py "detailed landscape" --steps 50 --cfg-scale 9.0

# Generate multiple variations
python generate_replicate.py "abstract art" --num-outputs 4

# Custom resolution
python generate_replicate.py "banner design" --width 1536 --height 512

# Reproducible with seed
python generate_replicate.py "test" --seed 42
```

### Use SD 1.5 (Faster)

```bash
# Faster generation with SD 1.5
python generate_replicate.py "quick test" --model sd15 --width 512 --height 512
```

### List Available Models

```bash
python generate_replicate.py --list-models
```

---

## Python Integration

### Basic Usage

```python
from generate_replicate import ReplicateImageGenerator

# Initialize (uses REPLICATE_API_TOKEN env var)
generator = ReplicateImageGenerator()

# Generate image
images = generator.generate_image(
    prompt="a majestic lion in the savanna",
    width=1024,
    height=1024,
    num_inference_steps=30,
    guidance_scale=7.5
)

# Save
images[0].save("lion.png")
```

### Advanced Usage

```python
# Generate multiple variations
images = generator.generate_image(
    prompt="fantasy character design",
    negative_prompt="blurry, low quality, distorted",
    width=1024,
    height=1024,
    num_outputs=4,  # Generate 4 variations
    num_inference_steps=40,
    guidance_scale=8.0,
    seed=12345,  # Reproducible
    model="sdxl"
)

# Save all
for i, image in enumerate(images, 1):
    image.save(f"character_{i}.png")
```

### Batch Processing

```python
prompts = [
    "a serene mountain landscape",
    "a futuristic city skyline",
    "abstract geometric patterns"
]

generator = ReplicateImageGenerator()

for i, prompt in enumerate(prompts):
    images = generator.generate_image(prompt)
    images[0].save(f"batch_{i+1}.png")
    print(f"Generated {i+1}/{len(prompts)}")
```

---

## Available Models

### SDXL (Stable Diffusion XL)

```bash
python generate_replicate.py "prompt" --model sdxl
```

**Specs**:
- **Resolution**: 1024×1024 native
- **Quality**: Excellent
- **Speed**: 10-20 seconds
- **Best for**: High-quality general purpose

### SD 1.5 (Stable Diffusion 1.5)

```bash
python generate_replicate.py "prompt" --model sd15
```

**Specs**:
- **Resolution**: 512×512 native
- **Quality**: Very good
- **Speed**: 5-10 seconds
- **Best for**: Fast iterations, lower resolution

---

## Pricing (October 2023)

### Free Tier
- **Credits**: $5-10 in free credits
- **Images**: ~200-500 SDXL images (1024×1024)
- **Renewal**: May not renew automatically

### Pay-as-you-go (After Free Credits)

| Model | Resolution | Cost/Image | 100 Images |
|-------|-----------|-----------|------------|
| SDXL | 1024×1024 | ~$0.02 | ~$2.00 |
| SDXL | 512×512 | ~$0.01 | ~$1.00 |
| SD 1.5 | 512×512 | ~$0.005 | ~$0.50 |

**Pricing factors**:
- Model used (SDXL more expensive than SD 1.5)
- Resolution (higher = more cost)
- Number of steps (more steps = more cost)
- Number of outputs

### Cost Examples

**Hobby use** (10 images/day):
- Daily: ~$0.20
- Monthly: ~$6.00

**Small project** (50 images/day):
- Daily: ~$1.00
- Monthly: ~$30.00

**Professional** (200 images/day):
- Daily: ~$4.00
- Monthly: ~$120.00

### Checking Your Usage

1. Go to: https://replicate.com/account/billing
2. View current usage
3. Set up billing alerts

---

## Troubleshooting

### Error: "API token required"

**Problem**: `REPLICATE_API_TOKEN` not set

**Solution**:
```bash
# Set the token
export REPLICATE_API_TOKEN="r8_your_token_here"

# Or create .env file
echo "REPLICATE_API_TOKEN=r8_your_token_here" > .env
```

### Error: "Unauthorized" or "Invalid token"

**Problem**: Wrong or expired API token

**Solution**:
1. Go to: https://replicate.com/account/api-tokens
2. Create a new token
3. Update your environment variable

### Error: "Insufficient credits"

**Problem**: Free credits exhausted

**Solution**:
1. Go to: https://replicate.com/account/billing
2. Add payment method
3. Add credits or enable auto-recharge

### Error: "Rate limit exceeded"

**Problem**: Too many requests

**Solution**:
- Wait 60 seconds
- Reduce generation frequency
- Contact Replicate for higher limits

### Slow Generation

**Normal**: 10-30 seconds for SDXL

**If slower**:
- High demand on Replicate servers
- Try SD 1.5 for faster results
- Reduce `num_inference_steps`

### Poor Image Quality

**Solutions**:
- Increase `--steps` (30 → 50)
- Increase `--cfg-scale` (7.5 → 9.0)
- Use more descriptive prompts
- Add negative prompts
- Use SDXL instead of SD 1.5

---

## Best Practices

### Writing Prompts

**Good prompts are**:
- Descriptive and specific
- Include style/mood keywords
- Mention desired quality

**Examples**:

❌ Bad:
```
python generate_replicate.py "dog"
```

✅ Good:
```bash
python generate_replicate.py "golden retriever puppy, professional photography, soft lighting, 8k"
```

### Using Negative Prompts

**Remove unwanted elements**:

```bash
python generate_replicate.py "portrait" \
  --negative "blurry, low quality, distorted, ugly, deformed"
```

### Reproducible Results

**Use seeds for consistency**:

```bash
# First generation
python generate_replicate.py "test prompt" --seed 42

# Same result every time
python generate_replicate.py "test prompt" --seed 42
```

### Cost Optimization

**Reduce costs**:
1. Use SD 1.5 for drafts/tests
2. Reduce steps for iterations (20-30)
3. Generate at lower resolution first
4. Use SDXL only for final output

---

## Security Best Practices

### Protect Your API Token

⚠️ **Never commit API tokens to git!**

**Add to `.gitignore`**:
```bash
echo ".env" >> .gitignore
echo "*.env" >> .gitignore
```

**Use environment variables**:
- Don't hardcode tokens in scripts
- Use `.env` file (and ignore it in git)
- Use secret managers for production

### Rotate Tokens Regularly

1. Create new token
2. Update environment variable
3. Delete old token from Replicate dashboard

### Monitor Usage

- Check billing regularly
- Set up alerts for unusual usage
- Review API access logs

---

## Comparison: Replicate vs Others

| Feature | Replicate | Azure | AWS | Local |
|---------|-----------|-------|-----|-------|
| **Free Tier** | ✅ $5-10 credits | ❌ No | ❌ No | ✅ Free |
| **Setup** | ⭐⭐⭐⭐⭐ Easy | ⭐⭐⭐ Moderate | ⭐⭐ Complex | ⭐⭐ Moderate |
| **GPU Required** | ❌ No | ❌ No | ❌ No | ✅ Yes |
| **SaaS Type** | Small SaaS | Giant SaaS | Giant SaaS | Not SaaS |
| **Developer Focus** | ✅ High | Medium | Medium | High |
| **Multiple Models** | ✅ Many | Few | Few | Many |
| **Cost/Image** | ~$0.02 | ~$0.018 | ~$0.02 | Free |
| **Documentation** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ |

**Best for**:
- **Replicate**: Developers, hobbyists, small projects, trying different models
- **Azure/AWS**: Enterprises, high volume, existing cloud infrastructure
- **Local**: High volume, privacy-critical, offline usage

---

## FAQs

### Q: How much free credit do I get?

**A**: In October 2023, new accounts got $5-10 in free credits. Check your account dashboard for exact amount.

### Q: Do free credits expire?

**A**: Yes, typically after 30 days or as specified in your account.

### Q: Can I run this offline?

**A**: No, Replicate requires internet connection as it runs in the cloud.

### Q: Is it safe for production?

**A**: Yes, Replicate is used by many companies. Check their SLA and uptime guarantees.

### Q: Can I use my own models?

**A**: Yes! Replicate allows you to deploy custom models. See: https://replicate.com/docs/guides/push-a-model

### Q: What if I need faster generation?

**A**: 
1. Use SD 1.5 instead of SDXL
2. Reduce number of steps
3. Consider dedicated GPU plan (contact Replicate)
4. Or use local GPU for high volume

---

## Additional Resources

- **Official Docs**: https://replicate.com/docs
- **Python Client**: https://github.com/replicate/replicate-python
- **Model Gallery**: https://replicate.com/explore
- **Pricing**: https://replicate.com/pricing
- **Status**: https://status.replicate.com/

---

## Next Steps

1. ✅ Generate your first image
2. ✅ Try different prompts and parameters
3. ✅ Experiment with both SDXL and SD 1.5
4. ✅ Integrate into your application
5. ✅ Set up billing alerts
6. ✅ Explore other models on Replicate

---

**Ready to generate? Run**:
```bash
python generate_replicate.py "your amazing prompt here"
```

🎨 Happy generating!
