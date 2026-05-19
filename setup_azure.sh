#!/bin/bash
# Quick Setup Script for Azure OpenAI Service
# No GPU required!

set -e

echo "=========================================="
echo "Azure OpenAI Service - Quick Setup"
echo "SaaS Text-to-Image Generation (No GPU!)"
echo "=========================================="
echo ""

# Check if we're on the right branch
current_branch=$(git branch --show-current 2>/dev/null || echo "unknown")
if [ "$current_branch" != "saas-azure-2023" ]; then
    echo "⚠️  Not on saas-azure-2023 branch"
    echo ""
    read -p "Switch to saas-azure-2023 branch? (y/n): " switch_branch
    if [ "$switch_branch" == "y" ]; then
        git checkout saas-azure-2023
        echo ""
    fi
fi

# Check Python version
echo "🐍 Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "   Python version: $python_version"
echo ""

# Install dependencies
echo "📦 Installing dependencies..."
echo "   Note: Lightweight install - only 50MB (no ML libraries!)"
echo ""

if command -v pip &> /dev/null; then
    pip install -r requirements.txt
elif command -v pip3 &> /dev/null; then
    pip3 install -r requirements.txt
else
    echo "❌ pip not found. Please install pip first."
    exit 1
fi

echo ""
echo "✓ Dependencies installed!"
echo ""

# Check for Azure credentials
echo "=========================================="
echo "Azure Credentials Setup"
echo "=========================================="
echo ""

if [ -z "$AZURE_OPENAI_KEY" ]; then
    echo "⚠️  AZURE_OPENAI_KEY not set"
    echo ""
    echo "To set up Azure OpenAI Service:"
    echo ""
    echo "1. Go to Azure Portal: https://portal.azure.com/"
    echo "2. Create an Azure OpenAI resource"
    echo "3. Deploy DALL-E 2 model"
    echo "4. Get your API key and endpoint"
    echo ""
    echo "See AZURE_SETUP.md for detailed instructions."
    echo ""
    read -p "Enter your Azure OpenAI API Key (or press Enter to skip): " user_key
    
    if [ -n "$user_key" ]; then
        export AZURE_OPENAI_KEY="$user_key"
        echo "   ✓ API Key set for this session"
        echo ""
        echo "To make it permanent, add to ~/.bashrc:"
        echo "   export AZURE_OPENAI_KEY=\"$user_key\""
    fi
else
    masked_key="${AZURE_OPENAI_KEY:0:8}...${AZURE_OPENAI_KEY: -4}"
    echo "✓ AZURE_OPENAI_KEY is set: $masked_key"
fi

echo ""

if [ -z "$AZURE_OPENAI_ENDPOINT" ]; then
    echo "⚠️  AZURE_OPENAI_ENDPOINT not set"
    echo ""
    read -p "Enter your Azure OpenAI Endpoint (or press Enter to skip): " user_endpoint
    
    if [ -n "$user_endpoint" ]; then
        export AZURE_OPENAI_ENDPOINT="$user_endpoint"
        echo "   ✓ Endpoint set for this session"
        echo ""
        echo "To make it permanent, add to ~/.bashrc:"
        echo "   export AZURE_OPENAI_ENDPOINT=\"$user_endpoint\""
    fi
else
    echo "✓ AZURE_OPENAI_ENDPOINT is set: $AZURE_OPENAI_ENDPOINT"
fi

echo ""

# Test setup
if [ -n "$AZURE_OPENAI_KEY" ] && [ -n "$AZURE_OPENAI_ENDPOINT" ]; then
    echo "=========================================="
    echo "Testing Azure Setup"
    echo "=========================================="
    echo ""
    
    python3 test_azure_setup.py
    
    test_result=$?
    
    if [ $test_result -eq 0 ]; then
        echo ""
        echo "=========================================="
        echo "✓ Setup Complete!"
        echo "=========================================="
        echo ""
        echo "You're ready to generate images!"
        echo ""
        echo "Quick Start:"
        echo ""
        echo "  # Generate an image"
        echo "  python generate_azure.py \"a beautiful sunset over mountains\""
        echo ""
        echo "  # High resolution"
        echo "  python generate_azure.py \"a robot\" --size 1024x1024"
        echo ""
        echo "  # Multiple images"
        echo "  python generate_azure.py \"abstract art\" --count 3"
        echo ""
        echo "📖 Documentation:"
        echo "  • README_SAAS.md - Overview"
        echo "  • AZURE_SETUP.md - Detailed setup"
        echo "  • BRANCHES.md - Compare all options"
        echo ""
    else
        echo ""
        echo "⚠️  Setup test failed. Please check your credentials."
        echo ""
        echo "See AZURE_SETUP.md for troubleshooting."
    fi
else
    echo "=========================================="
    echo "Setup incomplete"
    echo "=========================================="
    echo ""
    echo "Please set your Azure credentials and run again."
    echo ""
    echo "See AZURE_SETUP.md for detailed instructions:"
    echo "  cat AZURE_SETUP.md"
    echo ""
fi
