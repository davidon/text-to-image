# 🚀 Quick Reference Card (2023 Stable Version)

> 📍 **Legacy 2023 Branch** - Using Stable Diffusion v1.5 and proven 2023 tech  
> 🔄 Switch to `master` branch for latest features

## Version Info

- **Default Model**: Stable Diffusion v1.5 (most stable, 4GB VRAM minimum)
- **Gradio**: 3.50.2 (pre-v4, production-ready)
- **PyTorch**: 2.0.1 (stable)
- **Diffusers**: 0.21.4 (October 2023)

## Common Commands

### Generate Single Image
```bash
# Basic
python generate_local.py "a beautiful sunset"

# High quality
python generate_local.py "portrait of a wizard" --steps 50 --guidance 9.0

# Large image
python generate_local.py "mountain landscape" --width 768 --height 768

# Reproducible (same seed = same image)
python generate_local.py "abstract art" --seed 42
```

### Launch Web UI
```bash
python gradio_ui.py
# Open browser to: http://localhost:7860
```

### Batch Generate
```bash
# From text file
python batch_generate.py example_prompts.txt

# With custom settings
python batch_generate.py my_prompts.txt --steps 50 --width 768
```

### API Usage
```bash
# Set token
export HF_API_TOKEN="hf_xxxxx"

# Generate
python generate_api.py "a cute robot" --service huggingface
```

---

## Prompt Templates

### Photorealistic
```
[subject], photorealistic, highly detailed, 8k, sharp focus, professional photography
```

### Artistic
```
[subject], [art style], detailed, vibrant colors, masterpiece
```

### Fantasy
```
[subject], fantasy art, magical, ethereal, dramatic lighting, highly detailed
```

### Portrait
```
portrait of [subject], [style], detailed face, studio lighting, 8k, sharp focus
```

### Landscape
```
[location], [time of day], [weather], landscape photography, highly detailed, 8k
```

---

## Example Prompts

**Photorealistic:**
- `a majestic lion in the savanna at sunset, wildlife photography, highly detailed, 8k`
- `a bowl of ramen with steam rising, food photography, close-up, professional lighting`

**Artistic:**
- `a cozy cottage in autumn forest, oil painting, warm colors, detailed`
- `cyberpunk city at night, neon lights, raining, digital art, vibrant`

**Fantasy:**
- `a dragon made of fire flying over mountains, fantasy art, epic, detailed scales`
- `an elven city in a giant tree, magical lights, fantasy art, ethereal`

**Portrait:**
- `portrait of a steampunk inventor, Victorian era, detailed, dramatic lighting, 8k`
- `portrait of a space explorer, sci-fi, futuristic helmet, cinematic lighting`

**Abstract:**
- `abstract representation of music, colorful, flowing, digital art`
- `geometric patterns with golden ratio, minimalist, modern art`

---

## Parameter Cheat Sheet

### Steps
- `20` = Fast preview
- `30` = Balanced (default)
- `50` = High quality
- `100` = Maximum quality (slow)

### Guidance Scale
- `5-7` = Creative freedom
- `7.5` = Balanced (default)
- `10-12` = Strict prompt following
- `15+` = Very literal (may over-saturate)

### Image Sizes (512×512 base model)
- `512×512` = Fast, standard
- `512×768` = Portrait
- `768×512` = Landscape
- `768×768` = High quality (needs more VRAM)

### Negative Prompts
```
blurry, bad quality, distorted, ugly, duplicate, watermark, text, 
low resolution, deformed, disfigured, bad anatomy
```

---

## Common Issues

### Out of Memory
```bash
# Use smaller image
--width 512 --height 512

# Use CPU
--device cpu

# Enable memory optimization (automatic)
```

### Slow Generation
```bash
# Reduce steps
--steps 20

# Use smaller model
--model runwayml/stable-diffusion-v1-5

# Install xformers
pip install xformers
```

### Bad Quality
```bash
# Increase steps
--steps 50

# Adjust guidance
--guidance 9.0

# Better prompt
"detailed, high quality, 8k, sharp focus"

# Better negative prompt
"blurry, bad quality, distorted, ugly"
```

---

## File Structure

```
text-to-image/
├── generate_local.py      # Local generation (GPU/CPU)
├── generate_api.py        # API generation (cloud)
├── gradio_ui.py          # Web interface
├── batch_generate.py     # Batch processing
├── test_installation.py  # Test setup
├── setup.sh             # Quick setup script
├── requirements.txt      # Dependencies
├── example_prompts.txt   # Example prompts
├── README.md            # Full documentation
├── COMPARISON.md        # Feature comparison
└── outputs/             # Generated images (created automatically)
```

---

## Keyboard Shortcuts (Gradio UI)

- `Ctrl+Enter` = Generate
- `Ctrl+C` (terminal) = Stop server

---

## Environment Variables

```bash
# API tokens (optional)
export HF_API_TOKEN="hf_xxxxx"
export REPLICATE_API_TOKEN="r8_xxxxx"
export STABILITY_API_KEY="sk-xxxxx"

# Performance
export PYTORCH_CUDA_ALLOC_CONF=max_split_size_mb:512
```

---

## Tips

1. **Start simple**: Test with basic prompts first
2. **Iterate**: Generate → adjust prompt → regenerate
3. **Use negative prompts**: Avoid unwanted elements
4. **Keep seeds**: Save seed numbers for good images
5. **Batch similar**: Generate variations with same seed
6. **Read logs**: Check terminal output for errors
7. **Monitor VRAM**: Use `nvidia-smi` to check usage

---

## Resources

- 📖 Full docs: `README.md`
- 🔍 Choose option: `COMPARISON.md`
- 🎯 Prompt guide: https://stable-diffusion-art.com/prompt-guide/
- 💬 Community: https://huggingface.co/spaces

---

## Quick Test

```bash
# 1. Test installation
python test_installation.py

# 2. Generate test image
python generate_local.py "a cute robot waving" -o test.png

# 3. Check output
ls -lh test.png
```

---

**Need Help?** Check `README.md` for detailed documentation.
