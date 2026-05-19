# 🔷 Azure OpenAI Service Setup Guide

Complete guide to setting up and using Azure OpenAI Service for text-to-image generation (October 2023).

## 📋 Overview

**Azure OpenAI Service** provides enterprise-grade access to DALL-E 2 through Microsoft Azure's cloud infrastructure.

### Why Azure OpenAI?

✅ **Enterprise-Ready**: SLA-backed, secure, compliant  
✅ **No Local Hardware**: Fully cloud-based  
✅ **Integrated**: Works with Azure ecosystem  
✅ **Reliable**: Microsoft's infrastructure  
✅ **DALL-E 2**: High-quality image generation  
✅ **October 2023**: Stable, production-ready API  

### Service Details (Oct 2023)

- **Model**: DALL-E 2
- **API Version**: 2023-06-01-preview (stable)
- **Sizes**: 256x256, 512x512, 1024x1024
- **Limits**: 1-10 images per request
- **Response Time**: 10-30 seconds typical

## 🚀 Getting Started

### Step 1: Azure Account Setup

1. **Create Azure Account** (if you don't have one)
   - Go to: https://azure.microsoft.com/
   - Sign up for free account
   - New accounts get $200 free credits (30 days)

2. **Apply for Azure OpenAI Access**
   - Go to: https://aka.ms/oai/access
   - Fill out the application form
   - Wait for approval (typically 1-3 business days)
   - This was required in October 2023

### Step 2: Create Azure OpenAI Resource

Once approved:

1. **Go to Azure Portal**: https://portal.azure.com/

2. **Create Resource**:
   - Click "Create a resource"
   - Search for "Azure OpenAI"
   - Click "Create"

3. **Configure Resource**:
   ```
   Subscription: [Your subscription]
   Resource Group: [Create new or select existing]
   Region: East US (or other supported region)
   Name: my-openai-resource
   Pricing Tier: Standard S0
   ```

4. **Review + Create**

5. **Wait for Deployment** (1-2 minutes)

### Step 3: Deploy DALL-E Model

1. **Go to Your Resource**:
   - Navigate to your Azure OpenAI resource
   - Click "Go to Azure OpenAI Studio"

2. **Deploy Model**:
   - Click "Deployments" in the left menu
   - Click "Create new deployment"
   - Select "dall-e-2" model
   - Deployment name: `dall-e-2` (or your choice)
   - Click "Create"

### Step 4: Get API Credentials

1. **Get API Key**:
   - In Azure Portal, go to your OpenAI resource
   - Click "Keys and Endpoint" in left menu
   - Copy "KEY 1" (keep this secret!)

2. **Get Endpoint URL**:
   - Same page, copy "Endpoint"
   - Format: `https://YOUR-RESOURCE.openai.azure.com/`

## 🔧 Configuration

### Set Environment Variables

#### Linux/Mac:
```bash
export AZURE_OPENAI_KEY="your-api-key-here"
export AZURE_OPENAI_ENDPOINT="https://YOUR-RESOURCE.openai.azure.com/"
```

#### Windows (PowerShell):
```powershell
$env:AZURE_OPENAI_KEY="your-api-key-here"
$env:AZURE_OPENAI_ENDPOINT="https://YOUR-RESOURCE.openai.azure.com/"
```

#### Permanent (add to `~/.bashrc` or `~/.zshrc`):
```bash
echo 'export AZURE_OPENAI_KEY="your-key"' >> ~/.bashrc
echo 'export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"' >> ~/.bashrc
source ~/.bashrc
```

### Alternative: `.env` File

Create `.env` file in project root:
```bash
AZURE_OPENAI_KEY=your-api-key-here
AZURE_OPENAI_ENDPOINT=https://YOUR-RESOURCE.openai.azure.com/
```

Then load it:
```python
from dotenv import load_dotenv
load_dotenv()
```

## 💻 Usage

### Command Line

#### Basic Generation
```bash
python generate_azure.py "a cute cat wearing a hat"
```

#### Specify Output Size
```bash
python generate_azure.py "a sunset over mountains" --size 1024x1024
```

#### Multiple Images
```bash
python generate_azure.py "abstract art" --count 3 --output art.png
# Creates: art_1.png, art_2.png, art_3.png
```

#### Custom Deployment Name
```bash
python generate_azure.py "a robot" --deployment my-dalle-deployment
```

#### Pass Credentials Directly
```bash
python generate_azure.py "landscape" \
  --api-key "your-key" \
  --endpoint "https://your-resource.openai.azure.com/"
```

### Python Code

```python
from generate_azure import AzureOpenAIImageGenerator

# Initialize
generator = AzureOpenAIImageGenerator()

# Generate single image
image = generator.generate_image(
    prompt="a beautiful sunset over ocean",
    size="512x512"
)
image.save("sunset.png")

# Generate multiple images
images = generator.generate_image(
    prompt="abstract geometric art",
    size="1024x1024",
    n=3
)

for i, img in enumerate(images):
    img.save(f"art_{i}.png")
```

## 📊 Pricing (October 2023)

DALL-E 2 pricing through Azure OpenAI:

| Size | Price per Image |
|------|-----------------|
| 1024×1024 | $0.020 |
| 512×512 | $0.018 |
| 256×256 | $0.016 |

**Example Costs:**
- 100 images (512×512): $1.80
- 1,000 images (512×512): $18.00

**Free Credits:**
- New Azure accounts: $200 free credits (30 days)
- Enough for ~11,000 images at 512×512!

## 🎯 Best Practices

### Prompt Engineering

**Good Prompts:**
```
✓ "a professional photograph of a golden retriever in a park, sunny day, 4k"
✓ "oil painting of Venice canals at sunset, impressionist style"
✓ "modern minimalist logo for a tech company, clean lines, blue and white"
```

**Poor Prompts:**
```
✗ "dog" (too vague)
✗ "make it look good" (too abstract)
✗ "person face" (may be filtered for safety)
```

### Content Policy

Azure OpenAI has content filters to block:
- Violence, gore
- Adult content
- Hate symbols
- Public figures (may be restricted)
- Copyrighted characters

If your prompt is rejected, try:
- Make it more general
- Remove specific names
- Focus on art style rather than exact content

### Rate Limits

October 2023 limits:
- **TPM (Tokens Per Minute)**: Check your deployment
- **RPM (Requests Per Minute)**: Typically 10-60
- **Concurrent Requests**: Usually 3-5

Handle rate limits:
```python
import time

try:
    image = generator.generate_image(prompt)
except Exception as e:
    if "rate limit" in str(e).lower():
        print("Rate limited, waiting 60 seconds...")
        time.sleep(60)
        image = generator.generate_image(prompt)
```

## 🔍 Troubleshooting

### Error: "Access Denied"

**Solution**: Apply for Azure OpenAI access at https://aka.ms/oai/access

### Error: "Deployment not found"

**Solution**: 
1. Check deployment name in Azure OpenAI Studio
2. Ensure deployment is active
3. Use correct deployment name in `--deployment` parameter

### Error: "Invalid API key"

**Solution**:
1. Verify key in Azure Portal → Keys and Endpoint
2. Check for extra spaces in environment variable
3. Use KEY 1 or KEY 2 (both work)

### Error: "Content policy violation"

**Solution**: 
1. Revise your prompt to be more general
2. Remove potentially sensitive content
3. Check Azure's content policy guidelines

### Slow Response Times

**Causes**:
- High load on Azure service
- Generating 1024×1024 images (slower)
- Network latency

**Solutions**:
- Use 512×512 for faster results
- Implement retry logic
- Generate during off-peak hours

## 🆚 Azure vs Other Services

| Feature | Azure OpenAI | Replicate | Stability AI |
|---------|-------------|-----------|--------------|
| **Model** | DALL-E 2 | SD variants | SD official |
| **Setup** | Complex | Simple | Simple |
| **Enterprise** | ✅ SLA | ❌ | ⚠️ |
| **Compliance** | ✅ SOC2 | ❌ | ⚠️ |
| **Free Tier** | $200 credit | $5 credit | $10 credit |
| **Price/Image** | $0.016-0.020 | $0.0025-0.01 | $0.01-0.04 |
| **Speed** | Medium | Fast | Fast |
| **Quality** | Excellent | Excellent | Excellent |

**Choose Azure if:**
- ✅ You need enterprise SLA
- ✅ You use other Azure services
- ✅ You need compliance (HIPAA, SOC2, etc.)
- ✅ You prefer Microsoft ecosystem
- ✅ You need stable, predictable service

## 📚 Additional Resources

### Official Documentation
- Azure OpenAI Service: https://learn.microsoft.com/azure/ai-services/openai/
- DALL-E API Reference: https://learn.microsoft.com/azure/ai-services/openai/reference
- Pricing: https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/

### Azure Portal Links
- Portal: https://portal.azure.com/
- OpenAI Studio: https://oai.azure.com/
- Apply for Access: https://aka.ms/oai/access

### Support
- Azure Support: https://azure.microsoft.com/support/
- Documentation: https://learn.microsoft.com/azure/
- Community: https://techcommunity.microsoft.com/

## 🔐 Security Best Practices

1. **Never commit API keys to git**
   ```bash
   # Add to .gitignore
   echo ".env" >> .gitignore
   echo "*.key" >> .gitignore
   ```

2. **Use Azure Key Vault** (production)
   ```python
   from azure.identity import DefaultAzureCredential
   from azure.keyvault.secrets import SecretClient
   
   credential = DefaultAzureCredential()
   client = SecretClient(vault_url="https://myvault.vault.azure.net/", credential=credential)
   api_key = client.get_secret("openai-api-key").value
   ```

3. **Rotate keys regularly**
   - Use KEY 1, rotate KEY 2
   - Switch to KEY 2, rotate KEY 1
   - Do this monthly in production

4. **Monitor usage**
   - Check Azure Portal → Cost Management
   - Set up budget alerts
   - Review access logs

## 🎓 Next Steps

1. ✅ Complete Azure setup
2. ✅ Test with simple prompt
3. ✅ Review pricing and set budget
4. ✅ Explore prompt engineering
5. ✅ Integrate into your application

---

**Branch**: `saas-azure-2023`  
**Status**: Production-ready (October 2023)  
**Model**: DALL-E 2 via Azure OpenAI Service
