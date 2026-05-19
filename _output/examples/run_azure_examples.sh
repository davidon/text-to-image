#!/bin/bash
# Azure OpenAI Service Examples - October 2023
# Branch: azure-2023

set -e

OUTPUT_DIR="_output/azure-2023"
echo "🔷 Azure OpenAI Service Examples (DALL-E 2)"
echo "============================================"
echo ""

# Check for credentials
if [ -z "$AZURE_OPENAI_API_KEY" ] || [ -z "$AZURE_OPENAI_ENDPOINT" ]; then
    echo "❌ Error: Azure credentials not set"
    echo "Required environment variables:"
    echo "  - AZURE_OPENAI_API_KEY"
    echo "  - AZURE_OPENAI_ENDPOINT"
    echo "  - AZURE_OPENAI_DEPLOYMENT_NAME"
    echo ""
    echo "See AZURE_SETUP.md for setup instructions"
    exit 1
fi

echo "✓ Azure credentials found"
echo ""

# Example 1: Basic 1024×1024
echo "Example 1: Basic generation (1024×1024)"
python generate_azure.py \
    "a peaceful zen garden with cherry blossoms, photorealistic" \
    --size 1024x1024 \
    --output "$OUTPUT_DIR/example1_garden.png"

# Example 2: Portrait
echo ""
echo "Example 2: Professional portrait"
python generate_azure.py \
    "professional business portrait, neutral background, confident expression" \
    --size 1024x1024 \
    --output "$OUTPUT_DIR/example2_portrait.png"

# Example 3: Artistic style
echo ""
echo "Example 3: Artistic interpretation"
python generate_azure.py \
    "watercolor painting of a lighthouse at sunset, soft colors" \
    --size 1024x1024 \
    --output "$OUTPUT_DIR/example3_lighthouse.png"

# Example 4: Product photo
echo ""
echo "Example 4: Product photography"
python generate_azure.py \
    "modern smartwatch on marble surface, product photography, clean lighting" \
    --size 1024x1024 \
    --output "$OUTPUT_DIR/example4_product.png"

# Example 5: 512×512 for speed
echo ""
echo "Example 5: Smaller size for faster generation"
python generate_azure.py \
    "cute cartoon mascot character, friendly smile" \
    --size 512x512 \
    --output "$OUTPUT_DIR/example5_mascot.png"

# Example 6: Generate 2 variations
echo ""
echo "Example 6: Generate 2 variations"
python generate_azure.py \
    "abstract digital art, flowing shapes and gradients" \
    --size 1024x1024 \
    --n 2 \
    --output "$OUTPUT_DIR/example6_abstract.png"

echo ""
echo "✅ All examples generated successfully!"
echo "📁 Output directory: $OUTPUT_DIR"
echo ""
echo "💰 Cost estimate: ~$0.13 (7 images, mixed sizes)"
echo "⚠️  No free tier - all usage is billed"
