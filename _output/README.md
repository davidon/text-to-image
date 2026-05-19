# Output Examples Directory

This directory contains example generation scripts and outputs for all branches.

## Directory Structure

```
_output/
├── examples/                    # Example scripts for each branch
│   ├── run_replicate_examples.sh
│   ├── run_azure_examples.sh
│   ├── run_aws_examples.sh
│   ├── run_local_examples.sh
│   └── run_master_examples.sh
├── replicate-2023/             # Replicate API outputs
├── azure-2023/                 # Azure OpenAI Service outputs
├── aws-bedrock-2023/           # AWS Bedrock outputs
├── local-model-2023/           # Local SD 1.5 outputs
└── master/                     # Master branch outputs
```

## Running Examples

### Prerequisites

1. **Switch to the branch you want to test**:
   ```bash
   git checkout replicate-2023  # or azure-2023, aws-bedrock-2023, etc.
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up credentials** (for SaaS branches):
   - **Replicate**: `export REPLICATE_API_TOKEN="r8_..."`
   - **Azure**: Set `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT_NAME`
   - **AWS**: Run `aws configure`
   - **Local**: No credentials needed (requires GPU)

### Run Examples

```bash
# Replicate (free tier available!)
git checkout replicate-2023
bash _output/examples/run_replicate_examples.sh

# Azure (no free tier)
git checkout azure-2023
bash _output/examples/run_azure_examples.sh

# AWS Bedrock (no free tier)
git checkout aws-bedrock-2023
bash _output/examples/run_aws_examples.sh

# Local model (free, needs GPU)
git checkout local-model-2023
bash _output/examples/run_local_examples.sh

# Master (free, needs GPU)
git checkout master
bash _output/examples/run_master_examples.sh
```

## Example Breakdown

### Replicate Examples (7 examples)
1. **Landscape** - Basic SDXL generation (1024×1024)
2. **Portrait** - With negative prompt
3. **Abstract** - High guidance scale
4. **Robot** - Fast SD 1.5 generation (512×512)
5. **Dragon** - 4 variations at once
6. **City** - Reproducible with seed
7. **Banner** - Wide format (1536×512)

**Cost**: ~$0.14 (or use free tier credits!)

### Azure Examples (6 examples)
1. **Garden** - Photorealistic scene
2. **Portrait** - Professional headshot
3. **Lighthouse** - Artistic watercolor style
4. **Product** - Product photography
5. **Mascot** - Smaller 512×512
6. **Abstract** - 2 variations

**Cost**: ~$0.13

### AWS Bedrock Examples (7 examples)
1. **Climber** - Photographic style preset
2. **Battle** - Cinematic style
3. **Anime** - Anime style preset
4. **Spaceship** - Digital art style
5. **Forest** - Fantasy art with negative
6. **Building** - 3D model style
7. **Lion** - High quality with seed

**Cost**: ~$0.14

### Local Model Examples (5 examples)
1. **Sunset** - Basic generation
2. **Portrait** - With negative prompt
3. **Castle** - High quality (50 steps)
4. **Cyberpunk** - Reproducible seed
5. **Character** - Lower resolution

**Cost**: FREE (runs on GPU)

### Master Branch Examples (4 examples)
1. **Garden** - Modern implementation
2. **Dragon** - High resolution
3. **Food** - Advanced quality
4. **Abstract** - Batch generation

**Cost**: FREE (runs on GPU)

## Comparing Results

After running examples on different branches, compare:

- **Quality**: DALL-E 2 vs SDXL vs SD 1.5
- **Speed**: SaaS (15-30s) vs Local (5-10s with GPU)
- **Cost**: Free tier vs paid vs local
- **Style**: Different models have different aesthetics

## Cost Summary

| Branch | Examples | Total Cost | Notes |
|--------|----------|------------|-------|
| **Replicate** | 7 | ~$0.14 | Use free tier! |
| **Azure** | 6 | ~$0.13 | No free tier |
| **AWS** | 7 | ~$0.14 | No free tier |
| **Local-2023** | 5 | FREE | Needs GPU |
| **Master** | 4 | FREE | Needs GPU |

## Tips

1. **Start with Replicate** - Free tier covers all examples!
2. **Compare quality** - Generate same prompt on different branches
3. **Use seeds** - Reproducible results for fair comparison
4. **Monitor costs** - Check billing dashboards for SaaS

## Troubleshooting

### "Command not found: python"
Try `python3` instead of `python`

### "CUDA not available"
Local branches need GPU. Use SaaS branches instead.

### "API token invalid"
Regenerate token and update environment variable

### "Rate limit exceeded"
Wait 60 seconds or use different service

---

**Ready to generate?** Pick a branch and run the examples! 🎨
