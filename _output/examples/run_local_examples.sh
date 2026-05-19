#!/bin/bash
# Local Model Examples - October 2023
# Branch: local-model-2023

set -e

OUTPUT_DIR="_output/local-model-2023"
echo "💻 Local Model Examples (Stable Diffusion 1.5)"
echo "==============================================="
echo ""

# Check if we're on local branch
if ! [ -f "app.py" ]; then
    echo "❌ Error: Not on local model branch"
    echo "Switch to local-model-2023 branch first:"
    echo "  git checkout local-model-2023"
    exit 1
fi

# Check for GPU
if ! python -c "import torch; assert torch.cuda.is_available()" 2>/dev/null; then
    echo "⚠️  Warning: CUDA not available. Generation will be VERY slow on CPU."
    echo "Press Ctrl+C to cancel, or wait 5 seconds to continue..."
    sleep 5
fi

echo "✓ Ready for local generation"
echo ""

# Example 1: Basic generation
echo "Example 1: Basic generation"
python generate_local.py \
    "a beautiful sunset over ocean waves, peaceful atmosphere" \
    --output "$OUTPUT_DIR/example1_sunset.png"

# Example 2: Portrait
echo ""
echo "Example 2: Portrait with negative prompt"
python generate_local.py \
    "portrait of a wise elderly person, gentle expression" \
    --negative_prompt "blurry, distorted, ugly" \
    --output "$OUTPUT_DIR/example2_portrait.png"

# Example 3: High quality
echo ""
echo "Example 3: High quality with more steps"
python generate_local.py \
    "detailed fantasy castle on a cliff, dramatic lighting" \
    --num_inference_steps 50 \
    --guidance_scale 8.5 \
    --output "$OUTPUT_DIR/example3_castle.png"

# Example 4: Reproducible
echo ""
echo "Example 4: Reproducible with seed"
python generate_local.py \
    "cyberpunk street scene at night, neon lights" \
    --seed 42 \
    --output "$OUTPUT_DIR/example4_cyberpunk.png"

# Example 5: Lower resolution
echo ""
echo "Example 5: Lower resolution (faster)"
python generate_local.py \
    "cute animal character, cartoon style" \
    --width 512 \
    --height 512 \
    --output "$OUTPUT_DIR/example5_character.png"

echo ""
echo "✅ All examples generated successfully!"
echo "📁 Output directory: $OUTPUT_DIR"
echo ""
echo "💰 Cost: FREE (runs on your GPU)"
echo "⏱️  Time depends on your GPU (RTX 3060: ~5-10s per image)"
