# 🟧 AWS Bedrock Setup Guide

Complete guide to setting up and using AWS Bedrock for text-to-image generation with Stable Diffusion XL (October 2023).

## 📋 Overview

**AWS Bedrock** provides access to foundation models including Stability AI's Stable Diffusion XL through Amazon's managed infrastructure.

### Why AWS Bedrock?

✅ **No Local Hardware** - Fully cloud-based  
✅ **Stable Diffusion XL** - High-quality 1024×1024 images  
✅ **AWS Integration** - Works with AWS ecosystem  
✅ **Pay-As-You-Go** - No upfront costs  
✅ **Scalable** - Enterprise-grade infrastructure  
✅ **October 2023** - Stable, production-ready  

### Service Details (Oct 2023)

- **Model**: Stable Diffusion XL v1.0
- **Max Resolution**: 1024×1024 (native)
- **Supported Sizes**: 512×512, 768×768, 1024×1024, and more
- **Response Time**: 10-30 seconds typical
- **Regions**: us-east-1, us-west-2, eu-central-1, ap-northeast-1

## 🚀 Getting Started

### Step 1: AWS Account Setup

1. **Create AWS Account** (if you don't have one)
   - Go to: https://aws.amazon.com/
   - Sign up for free account
   - New accounts get 12 months free tier (some services)

2. **Enable AWS Bedrock** (Required)
   - Go to: https://console.aws.amazon.com/bedrock/
   - Click "Get Started" or "Model access"
   - Request access to foundation models
   - Wait for approval (typically instant to few hours)

### Step 2: Request Model Access

1. **Navigate to Bedrock Console**:
   - Go to: https://console.aws.amazon.com/bedrock/
   - Select your region (us-east-1 recommended)

2. **Request Model Access**:
   - Click "Model access" in left sidebar
   - Find "Stable Diffusion XL" by Stability AI
   - Click "Request model access"
   - Accept terms and conditions
   - Submit request

3. **Wait for Approval**:
   - Usually instant for Stable Diffusion
   - Check status in "Model access" page
   - Status should show "Access granted"

### Step 3: Create IAM User (Recommended for CLI)

1. **Go to IAM Console**:
   - Visit: https://console.aws.amazon.com/iam/

2. **Create User**:
   - Click "Users" → "Create user"
   - Username: `bedrock-user` (or your choice)
   - Check "Provide user access to AWS Management Console" (optional)
   - Click "Next"

3. **Set Permissions**:
   - Choose "Attach policies directly"
   - Search for and select: `AmazonBedrockFullAccess`
   - Or create custom policy (see below)
   - Click "Next" → "Create user"

4. **Create Access Keys**:
   - Click on the created user
   - Go to "Security credentials" tab
   - Click "Create access key"
   - Choose "Command Line Interface (CLI)"
   - Check confirmation box
   - Click "Create access key"
   - **Save the Access Key ID and Secret Access Key**

### Step 4: Configure AWS CLI

#### Option A: Using AWS CLI (Recommended)

```bash
# Install AWS CLI (if not installed)
# Linux/Mac:
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install

# Or use package manager:
# brew install awscli  # Mac
# apt install awscli   # Ubuntu

# Configure credentials
aws configure

# You'll be prompted for:
AWS Access Key ID: YOUR_ACCESS_KEY_ID
AWS Secret Access Key: YOUR_SECRET_ACCESS_KEY
Default region name: us-east-1
Default output format: json
```

#### Option B: Using Environment Variables

```bash
# Linux/Mac:
export AWS_ACCESS_KEY_ID="your-access-key-id"
export AWS_SECRET_ACCESS_KEY="your-secret-access-key"
export AWS_DEFAULT_REGION="us-east-1"

# Add to ~/.bashrc or ~/.zshrc for persistence
echo 'export AWS_ACCESS_KEY_ID="your-key"' >> ~/.bashrc
echo 'export AWS_SECRET_ACCESS_KEY="your-secret"' >> ~/.bashrc
echo 'export AWS_DEFAULT_REGION="us-east-1"' >> ~/.bashrc
source ~/.bashrc
```

#### Option C: Using Credentials File

Create `~/.aws/credentials`:
```ini
[default]
aws_access_key_id = YOUR_ACCESS_KEY_ID
aws_secret_access_key = YOUR_SECRET_ACCESS_KEY
```

Create `~/.aws/config`:
```ini
[default]
region = us-east-1
output = json
```

## 💻 Usage

### Command Line

#### Basic Generation
```bash
python generate_bedrock.py "a beautiful sunset over mountains"
```

#### High Resolution (SDXL Native)
```bash
python generate_bedrock.py "a cyberpunk city at night" --width 1024 --height 1024
```

#### With Negative Prompt
```bash
python generate_bedrock.py "a cute robot" \
  --negative "blurry, low quality, distorted"
```

#### With Style Preset
```bash
python generate_bedrock.py "a dragon" --style fantasy-art
```

#### Full Control
```bash
python generate_bedrock.py "portrait of a wizard" \
  --width 1024 \
  --height 1024 \
  --steps 50 \
  --cfg-scale 9.0 \
  --style cinematic \
  --seed 12345 \
  --output wizard.png
```

#### Different Region
```bash
python generate_bedrock.py "landscape" --region us-west-2
```

#### Using AWS Profile
```bash
python generate_bedrock.py "test" --profile my-aws-profile
```

### Python Code

```python
from generate_bedrock import AWSBedrockImageGenerator

# Initialize (uses AWS credentials automatically)
generator = AWSBedrockImageGenerator(region_name="us-east-1")

# Generate
image = generator.generate_image(
    prompt="a majestic lion in the savanna",
    width=1024,
    height=1024,
    steps=30,
    cfg_scale=7.0
)

# Save
image.save("lion.png")
```

## 🎨 Style Presets

Stable Diffusion XL on Bedrock supports style presets:

| Style | Description |
|-------|-------------|
| `photographic` | Realistic photo style |
| `digital-art` | Digital artwork |
| `cinematic` | Movie/film aesthetic |
| `anime` | Japanese animation style |
| `comic-book` | Comic book art |
| `fantasy-art` | Fantasy illustration |
| `line-art` | Line drawing style |
| `origami` | Paper folding style |
| `3d-model` | 3D rendered look |
| `analog-film` | Vintage film photo |
| `neon-punk` | Cyberpunk neon style |
| `isometric` | Isometric perspective |

Example:
```bash
python generate_bedrock.py "a castle" --style fantasy-art
```

## 📊 Pricing (October 2023)

**AWS Bedrock - Stable Diffusion XL Pricing:**

| Resolution | Price per Image |
|------------|-----------------|
| 512×512 | ~$0.018 |
| 768×768 | ~$0.036 |
| 1024×1024 | ~$0.040 |

*Pricing may vary by region and is subject to change*

**Example Costs:**
- 100 images (512×512): ~$1.80
- 100 images (1024×1024): ~$4.00
- 1,000 images (1024×1024): ~$40.00

**Note**: No minimum commitment, pay only for what you use.

## 🆚 AWS Bedrock vs Azure OpenAI

| Feature | AWS Bedrock | Azure OpenAI |
|---------|-------------|--------------|
| **Model** | Stable Diffusion XL | DALL-E 2 |
| **Max Size** | 1024×1024 (native) | 1024×1024 |
| **Style** | SD style | DALL-E style |
| **Setup** | Moderate | Moderate |
| **Price/Image** | $0.018-0.040 | $0.016-0.020 |
| **Integration** | AWS ecosystem | Azure ecosystem |
| **Style Presets** | ✅ Yes (12+) | ❌ No |
| **Control** | More parameters | Simpler |
| **Quality** | Excellent (SDXL) | Excellent (DALL-E 2) |

**Choose AWS Bedrock if:**
- ✅ You use AWS services
- ✅ You want Stable Diffusion XL quality
- ✅ You need style presets
- ✅ You want more control over generation

## 🔧 Advanced Configuration

### Custom IAM Policy (Least Privilege)

Instead of `AmazonBedrockFullAccess`, create custom policy:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "bedrock:InvokeModel"
      ],
      "Resource": [
        "arn:aws:bedrock:*::foundation-model/stability.stable-diffusion-xl-v1"
      ]
    }
  ]
}
```

### Using Multiple AWS Profiles

```bash
# Setup profiles
aws configure --profile work
aws configure --profile personal

# Use specific profile
python generate_bedrock.py "test" --profile work
```

### Environment Variables

```bash
# Full configuration via env vars
export AWS_ACCESS_KEY_ID="your-key"
export AWS_SECRET_ACCESS_KEY="your-secret"
export AWS_DEFAULT_REGION="us-east-1"
export AWS_PROFILE="default"  # Optional
```

## 🐛 Troubleshooting

### Error: "Access Denied"

**Solution**:
1. Check Bedrock is enabled: https://console.aws.amazon.com/bedrock/
2. Verify model access is granted (Stable Diffusion XL)
3. Check IAM user has `bedrock:InvokeModel` permission
4. Ensure you're in a supported region

### Error: "Model not found"

**Solution**:
1. Check region - Bedrock is not available in all regions
2. Try us-east-1: `--region us-east-1`
3. Verify model access is approved in Bedrock console

### Error: "Invalid credentials"

**Solution**:
1. Run `aws configure` to set up credentials
2. Check `~/.aws/credentials` file exists and is correct
3. Verify access key is active in IAM console
4. Test with: `aws sts get-caller-identity`

### Error: "Throttling exception"

**Solution**:
1. You're hitting rate limits
2. Wait 60 seconds and retry
3. Implement exponential backoff
4. Contact AWS to increase quotas

### Slow Generation

**Normal behavior**:
- 10-20 seconds for 512×512
- 20-30 seconds for 1024×1024
- SDXL is high-quality but takes time

**Tips**:
- Use fewer steps (20-30 instead of 50)
- Cache results for repeated prompts
- Consider batch processing

## 📚 Additional Resources

### Official Documentation
- AWS Bedrock: https://aws.amazon.com/bedrock/
- Bedrock User Guide: https://docs.aws.amazon.com/bedrock/
- Stability AI Models: https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters-diffusion.html
- Pricing: https://aws.amazon.com/bedrock/pricing/

### AWS Console Links
- Bedrock Console: https://console.aws.amazon.com/bedrock/
- IAM Console: https://console.aws.amazon.com/iam/
- CloudWatch (monitoring): https://console.aws.amazon.com/cloudwatch/

### Tools
- AWS CLI: https://aws.amazon.com/cli/
- Boto3 Documentation: https://boto3.amazonaws.com/v1/documentation/api/latest/index.html

## 🔐 Security Best Practices

1. **Never commit credentials to git**:
   ```bash
   echo ".env" >> .gitignore
   echo "~/.aws/credentials" >> .gitignore
   ```

2. **Use IAM roles** (when on EC2/Lambda):
   ```python
   # No credentials needed - uses instance role automatically
   generator = AWSBedrockImageGenerator()
   ```

3. **Rotate access keys regularly**:
   - Create new key in IAM
   - Update credentials
   - Delete old key

4. **Use least privilege IAM policies**:
   - Only grant `bedrock:InvokeModel`
   - Restrict to specific models if needed

5. **Enable CloudTrail logging**:
   - Monitor API calls
   - Audit access patterns

## 🎓 Next Steps

1. ✅ Complete AWS account setup
2. ✅ Enable Bedrock and get model access
3. ✅ Configure AWS credentials
4. ✅ Test with simple generation
5. ✅ Explore style presets
6. ✅ Integrate into your application

---

**Branch**: `aws-bedrock-2023`  
**Status**: Production-ready (October 2023)  
**Model**: Stable Diffusion XL via AWS Bedrock
