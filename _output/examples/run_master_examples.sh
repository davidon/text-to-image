#!/bin/bash
# Master Branch Examples - Modern Version
# Branch: master

set -e

OUTPUT_DIR="_output/master"
echo "🚀 Master Branch Examples (Modern Local)"
echo "========================================"
echo ""

# Check if we're on master branch
if ! [ -f "app.py" ]; then
    echo "❌ Error: Not on master branch"
    echo "Switch to master branch first:"
    echo "  git checkout master"
    exit 1
fi

# Check for GPU
if ! python -c "import torch; assert torch.cuda.is_available()" 2>/dev/null; then
    echo "⚠️  Warning: CUDA not available. Generation will be VERY slow on CPU."
    echo "Press Ctrl+C to cancel, or wait 5 seconds to continue..."
    sleep 5
fi

echo "✓ Ready for generation"
echo ""

# Example 1: Basic generation
echo "Example 1: Basic generation"
python app.py generate \
    "a serene japanese garden with koi pond, morning light" \
    --output "$OUTPUT_DIR/example1_garden.png"

# Example 2: High resolution
echo ""
echo "Example 2: High resolution"
python app.py generate \
    "detailed fantasy dragon, intricate scales, majestic" \
    --width 768 \
    --height 768 \
    --output "$OUTPUT_DIR/example2_dragon.png"

# Example 3: Advanced parameters
echo ""
echo "Example 3: Advanced quality settings"
python app.py generate \
    "professional food photography, gourmet dish, soft lighting" \
    --steps 50 \
    --guidance 9.0 \
    --output "$OUTPUT_DIR/example3_food.png"

# Example 4: Batch generation
echo ""
echo "Example 4: Batch generation"
python app.py generate \
    "abstract geometric art, vibrant colors" \
    --num_images 4 \
    --output "$OUTPUT_DIR/example4_abstract.png"

echo ""
echo "✅ All examples generated successfully!"
echo "📁 Output directory: $OUTPUT_DIR"
echo ""
echo "💰 Cost: FREE (runs on your GPU)"
echo "🎨 Uses latest diffusers and optimizations"
