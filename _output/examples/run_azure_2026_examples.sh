#!/bin/bash
# Azure OpenAI Service Examples - May 2026 (Modern SDK)
# Branch: azure-2026

set -e

OUTPUT_DIR="_output/azure-2026"
echo "🔷 Azure OpenAI Service Examples (May 2026 - DALL-E 3)"
echo "======================================================="
echo ""

# Check for credentials
if [ -z "$AZURE_OPENAI_API_KEY" ] || [ -z "$AZURE_OPENAI_ENDPOINT" ]; then
    echo "❌ Error: Azure credentials not set"
    echo "Required environment variables:"
    echo "  - AZURE_OPENAI_API_KEY"
    echo "  - AZURE_OPENAI_ENDPOINT"
    echo "  - AZURE_OPENAI_DEPLOYMENT_NAME (default: dall-e-3)"
    echo ""
    echo "See UPDATE_AZURE_2026.md for setup instructions"
    exit 1
fi

echo "✓ Azure credentials found"
echo "✓ Using modern OpenAI SDK 1.35.0"
echo ""

# Example 1: DALL-E 3 standard quality
echo "Example 1: DALL-E 3 standard quality (1024×1024)"
python generate_azure_modern.py \
    "a peaceful zen garden with cherry blossoms, photorealistic" \
    --size 1024x1024 \
    --quality standard \
    --style vivid \
    --output "$OUTPUT_DIR/example1_garden.png"

# Example 2: DALL-E 3 HD quality
echo ""
echo "Example 2: DALL-E 3 HD quality (better but 2x cost)"
python generate_azure_modern.py \
    "professional business portrait, neutral background, confident expression" \
    --size 1024x1024 \
    --quality hd \
    --style natural \
    --output "$OUTPUT_DIR/example2_portrait_hd.png"

# Example 3: Wide format
echo ""
echo "Example 3: Wide format (1792×1024)"
python generate_azure_modern.py \
    "epic fantasy landscape with mountains and waterfalls" \
    --size 1792x1024 \
    --quality standard \
    --style vivid \
    --output "$OUTPUT_DIR/example3_wide.png"

# Example 4: Tall format
echo ""
echo "Example 4: Tall format (1024×1792)"
python generate_azure_modern.py \
    "tall skyscraper architecture, modern design, glass and steel" \
    --size 1024x1792 \
    --quality standard \
    --output "$OUTPUT_DIR/example4_tall.png"

# Example 5: Natural style
echo ""
echo "Example 5: Natural style (more realistic)"
python generate_azure_modern.py \
    "product photo of modern smartwatch on wooden desk" \
    --size 1024x1024 \
    --quality standard \
    --style natural \
    --output "$OUTPUT_DIR/example5_product.png"

# Example 6: Vivid style
echo ""
echo "Example 6: Vivid style (more dramatic)"
python generate_azure_modern.py \
    "sunset over ocean with dramatic colorful clouds" \
    --size 1024x1024 \
    --quality standard \
    --style vivid \
    --output "$OUTPUT_DIR/example6_sunset.png"

echo ""
echo "✅ All examples generated successfully!"
echo "📁 Output directory: $OUTPUT_DIR"
echo ""
echo "💰 Cost estimate: ~$0.40 (5 standard + 1 HD + 1 wide)"
echo "⚠️  No free tier - all usage is billed"
echo ""
echo "📦 Modern SDK: openai 1.35.0 (May 2026)"
echo "🎨 Model: DALL-E 3 (supports quality/style control)"
