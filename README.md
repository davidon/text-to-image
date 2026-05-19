# 🎨 Text-to-Image Generator

Generate images from text prompts using the most popular free tools: **Stable Diffusion**, **Gradio**, and various APIs.

## 🚀 Quick Start

### Option 1: Local Generation (Recommended)

Best for: Privacy, unlimited generations, customization

```bash
# Install dependencies
pip install -r requirements.txt

# Generate an image
python generate_local.py "a beautiful sunset over mountains, oil painting style" -o sunset.png

# Advanced usage
python generate_local.py "a cyberpunk city with neon lights" \
    --steps 50 \
    --guidance 8.0 \
    --width 768 \
    --height 768 \
    --seed 42
```

### Option 2: Web UI (Easiest)

Best for: Interactive use, experimentation

```bash
# Launch Gradio web interface
python gradio_ui.py

# Open browser to http://localhost:7860
```

### Option 3: API Services (No GPU Required)

Best for: Limited hardware, quick testing

```bash
# Set up API token (choose one)
export HF_API_TOKEN="your_token_here"          # Hugging Face (Free tier)
export REPLICATE_API_TOKEN="your_token_here"   # Replicate
export STABILITY_API_KEY="your_token_here"     # Stability AI

# Generate using API
python generate_api.py "a majestic lion" --service huggingface
```

## 📦 Installation

### System Requirements

- **Local Generation**: 
  - GPU: NVIDIA GPU with 6GB+ VRAM (recommended) or CPU (slower)
  - RAM: 8GB minimum, 16GB recommended
  - Disk: ~5GB for model storage

- **API Generation**: 
  - No GPU required
  - Internet connection needed

### Install Dependencies

```bash
# Basic installation
pip install -r requirements.txt

# For GPU acceleration (NVIDIA only)
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118

# For memory-efficient attention (optional, recommended)
pip install xformers
```

## 🎯 Usage Examples

### Command Line

```bash
# Basic generation
python generate_local.py "a cute cat wearing a hat"

# High quality with more steps
python generate_local.py "portrait of a warrior" --steps 50 --guidance 9.0

# Larger image
python generate_local.py "mountain landscape" --width 768 --height 512

# Reproducible results with seed
python generate_local.py "abstract art" --seed 12345

# Use different model
python generate_local.py "anime character" \
    --model "runwayml/stable-diffusion-v1-5"
```

### Python Code

```python
from generate_local import setup_pipeline, generate_image

# Load model once
pipe = setup_pipeline()

# Generate multiple images
prompts = [
    "a serene lake at dawn",
    "a futuristic robot",
    "a delicious pizza"
]

for i, prompt in enumerate(prompts):
    image = generate_image(prompt, pipe)
    image.save(f"image_{i}.png")
```

## 🎨 Tips for Better Results

### Prompt Engineering

**Good prompts include:**
- Subject: "a red dragon"
- Style: "oil painting", "photorealistic", "anime style"
- Details: "detailed", "8k", "highly detailed"
- Lighting: "dramatic lighting", "soft light", "golden hour"
- Composition: "close-up", "wide angle", "portrait"

**Examples:**
```
✓ "a majestic red dragon perched on a mountain peak, fantasy art, detailed scales, dramatic lighting, 4k"
✗ "dragon"

✓ "a bowl of ramen with chopsticks, steam rising, food photography, close-up, shallow depth of field"
✗ "food"
```

### Negative Prompts

Use negative prompts to avoid unwanted elements:
```
blurry, bad quality, distorted, ugly, duplicate, watermark, text, low resolution
```

### Parameters Guide

- **Steps (20-50)**: More steps = better quality but slower
  - 20-25: Fast, good for testing
  - 30-40: Balanced quality
  - 50+: Highest quality, diminishing returns

- **Guidance Scale (7-15)**: How closely to follow prompt
  - 7-8: Natural, diverse results
  - 10-12: Stronger prompt adherence
  - 15+: Very literal, may oversaturate

- **Image Size**: Use multiples of 64 or 8
  - 512×512: Standard, fastest
  - 768×768: High quality
  - 1024×1024: Very high quality (needs more VRAM)

## 🔧 Available Models

### Local Models (Hugging Face)

1. **stabilityai/stable-diffusion-2-1** ⭐ (Default)
   - Latest version, best quality
   - 768×768 native resolution

2. **runwayml/stable-diffusion-v1-5**
   - Fast, widely used
   - Great for general purposes

3. **CompVis/stable-diffusion-v1-4**
   - Original model
   - Good baseline

4. **stabilityai/stable-diffusion-xl-base-1.0**
   - Highest quality (needs more VRAM)
   - 1024×1024 native resolution

### API Services

1. **Hugging Face Inference API** (Free tier)
   - Sign up: https://huggingface.co
   - Get token: Settings → Access Tokens
   - Free tier: Rate limited

2. **Replicate** (Pay-per-use, free credits)
   - Sign up: https://replicate.com
   - Get token: Account → API Tokens
   - Free credits on signup

3. **Stability AI** (Free credits)
   - Sign up: https://platform.stability.ai
   - Get API key: Account → API Keys
   - Free credits on signup

## 🐛 Troubleshooting

### CUDA Out of Memory

```bash
# Enable memory optimizations
export PYTORCH_CUDA_ALLOC_CONF=max_split_size_mb:512

# Or use smaller images
python generate_local.py "prompt" --width 512 --height 512

# Or use CPU (slower)
python generate_local.py "prompt" --device cpu
```

### Slow Generation

1. Install xformers: `pip install xformers`
2. Use GPU instead of CPU
3. Reduce steps: `--steps 20`
4. Use smaller model: `--model runwayml/stable-diffusion-v1-5`

### Import Errors

```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Check torch installation
python -c "import torch; print(torch.__version__)"
```

## 📚 Resources

- **Stable Diffusion**: https://github.com/CompVis/stable-diffusion
- **Diffusers Library**: https://github.com/huggingface/diffusers
- **Gradio**: https://gradio.app
- **Prompt Guide**: https://stable-diffusion-art.com/prompt-guide/
- **Model Hub**: https://huggingface.co/models?pipeline_tag=text-to-image

## 🤝 Contributing

Feel free to add new features:
- Support for more models
- Additional parameters
- Better UI
- Batch processing
- Image-to-image generation
- Inpainting

## 📝 License

MIT License - Feel free to use for personal and commercial projects.

---

**Note**: First run will download ~5GB model files. Subsequent runs will be much faster.
