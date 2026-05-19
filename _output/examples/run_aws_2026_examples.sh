#!/bin/bash
# AWS Bedrock Examples - May 2026 (Modern)
# Branch: aws-bedrock-2026

set -e

OUTPUT_DIR="_output/aws-bedrock-2026"
echo "🟧 AWS Bedrock Examples (May 2026 - Latest SDK)"
echo "================================================"
echo ""

# Check AWS credentials
if ! aws sts get-caller-identity &>/dev/null; then
    echo "❌ Error: AWS credentials not configured"
    echo "Run: aws configure"
    echo "Or set AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY"
    echo ""
    echo "See UPDATE_AWS_2026.md for setup instructions"
    exit 1
fi

echo "✓ AWS credentials found"
echo "✓ Using modern boto3 1.34.100"
echo ""

# Example 1: Photographic style
echo "Example 1: Photographic style preset"
python generate_bedrock.py \
    "portrait of a mountain climber, dramatic lighting" \
    --style photographic \
    --output "$OUTPUT_DIR/example1_climber.png"

# Example 2: Cinematic style
echo ""
echo "Example 2: Cinematic style"
python generate_bedrock.py \
    "epic battle scene with dragons, dramatic clouds" \
    --style cinematic \
    --steps 40 \
    --output "$OUTPUT_DIR/example2_battle.png"

# Example 3: Anime style
echo ""
echo "Example 3: Anime style preset"
python generate_bedrock.py \
    "anime character with magical powers, glowing effects" \
    --style anime \
    --output "$OUTPUT_DIR/example3_anime.png"

# Example 4: Digital art
echo ""
echo "Example 4: Digital art style"
python generate_bedrock.py \
    "futuristic spaceship interior, sci-fi, detailed controls" \
    --style digital-art \
    --cfg-scale 8.0 \
    --output "$OUTPUT_DIR/example4_spaceship.png"

# Example 5: Fantasy art
echo ""
echo "Example 5: Fantasy art with negative prompt"
python generate_bedrock.py \
    "enchanted forest with glowing mushrooms, magical atmosphere" \
    --negative "dark, scary, horror" \
    --style fantasy-art \
    --output "$OUTPUT_DIR/example5_forest.png"

# Example 6: 3D model style
echo ""
echo "Example 6: 3D model style"
python generate_bedrock.py \
    "modern architecture building design, clean lines" \
    --style 3d-model \
    --output "$OUTPUT_DIR/example6_building.png"

# Example 7: High quality with seed
echo ""
echo "Example 7: High quality reproducible"
python generate_bedrock.py \
    "majestic lion portrait, detailed fur, golden hour lighting" \
    --steps 50 \
    --cfg-scale 9.0 \
    --seed 12345 \
    --style photographic \
    --output "$OUTPUT_DIR/example7_lion.png"

echo ""
echo "✅ All examples generated successfully!"
echo "📁 Output directory: $OUTPUT_DIR"
echo ""
echo "💰 Cost estimate: ~$0.14 (7 SDXL images at 1024×1024)"
echo "⚠️  No free tier - all usage is billed"
echo ""
echo "📦 Modern SDK: boto3 1.34.100 (May 2026)"
echo "🎨 Model: Stable Diffusion XL v1.0 (check console for new models!)"
