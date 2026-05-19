#!/usr/bin/env python3
"""
Test Azure OpenAI Service Setup
Verify credentials and connectivity without generating images
"""

import os
import sys


def check_environment():
    """Check if environment variables are set"""
    print("=" * 60)
    print("AZURE OPENAI SERVICE - ENVIRONMENT CHECK")
    print("=" * 60)
    print()
    
    api_key = os.getenv("AZURE_OPENAI_KEY")
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    
    print("📋 Checking Environment Variables...")
    print()
    
    if api_key:
        masked_key = api_key[:8] + "..." + api_key[-4:] if len(api_key) > 12 else "***"
        print(f"  ✓ AZURE_OPENAI_KEY: {masked_key}")
    else:
        print(f"  ✗ AZURE_OPENAI_KEY: Not set")
    
    if endpoint:
        print(f"  ✓ AZURE_OPENAI_ENDPOINT: {endpoint}")
    else:
        print(f"  ✗ AZURE_OPENAI_ENDPOINT: Not set")
    
    print()
    
    if not api_key or not endpoint:
        print("❌ Missing credentials!")
        print()
        print("Please set environment variables:")
        print()
        print("  Linux/Mac:")
        print('    export AZURE_OPENAI_KEY="your-api-key"')
        print('    export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"')
        print()
        print("  Windows PowerShell:")
        print('    $env:AZURE_OPENAI_KEY="your-api-key"')
        print('    $env:AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"')
        print()
        print("See AZURE_SETUP.md for detailed instructions.")
        return False
    
    return True


def check_dependencies():
    """Check if required packages are installed"""
    print("=" * 60)
    print("CHECKING DEPENDENCIES")
    print("=" * 60)
    print()
    
    required_packages = {
        "requests": "requests",
        "PIL": "Pillow",
        "openai": "openai"
    }
    
    missing = []
    
    for module, package in required_packages.items():
        try:
            __import__(module)
            print(f"  ✓ {package}")
        except ImportError:
            print(f"  ✗ {package} - MISSING")
            missing.append(package)
    
    print()
    
    if missing:
        print(f"❌ Missing packages: {', '.join(missing)}")
        print()
        print("Install with:")
        print("  pip install -r requirements.txt")
        return False
    
    print("✓ All dependencies installed!")
    return True


def test_connection():
    """Test connection to Azure OpenAI (without generating)"""
    print()
    print("=" * 60)
    print("TESTING AZURE CONNECTION")
    print("=" * 60)
    print()
    
    try:
        import requests
        
        api_key = os.getenv("AZURE_OPENAI_KEY")
        endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        
        # Try to list deployments (lightweight test)
        url = f"{endpoint.rstrip('/')}/openai/deployments"
        params = {"api-version": "2023-06-01-preview"}
        headers = {"api-key": api_key}
        
        print("🔍 Connecting to Azure OpenAI Service...")
        print(f"   Endpoint: {endpoint}")
        print()
        
        response = requests.get(url, headers=headers, params=params, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            print("✓ Connection successful!")
            print()
            
            if "data" in data and len(data["data"]) > 0:
                print("📦 Available Deployments:")
                for deployment in data["data"]:
                    name = deployment.get("id", "Unknown")
                    model = deployment.get("model", "Unknown")
                    print(f"   • {name} (model: {model})")
                print()
                print("💡 Use --deployment parameter to specify which one to use")
            else:
                print("⚠ No deployments found.")
                print()
                print("Please create a deployment in Azure OpenAI Studio:")
                print("  1. Go to https://oai.azure.com/")
                print("  2. Click 'Deployments'")
                print("  3. Create a new DALL-E 2 deployment")
            
            return True
            
        elif response.status_code == 401:
            print("❌ Authentication failed!")
            print()
            print("Possible issues:")
            print("  • API key is incorrect")
            print("  • API key has been rotated/revoked")
            print()
            print("Solution:")
            print("  1. Go to Azure Portal")
            print("  2. Navigate to your OpenAI resource")
            print("  3. Click 'Keys and Endpoint'")
            print("  4. Copy a fresh API key")
            return False
            
        elif response.status_code == 404:
            print("❌ Endpoint not found!")
            print()
            print("Possible issues:")
            print("  • Endpoint URL is incorrect")
            print("  • Resource name is wrong")
            print()
            print("Solution:")
            print("  1. Go to Azure Portal")
            print("  2. Navigate to your OpenAI resource")
            print("  3. Click 'Keys and Endpoint'")
            print("  4. Copy the correct endpoint")
            return False
            
        else:
            print(f"❌ Connection failed with status {response.status_code}")
            print()
            print(f"Response: {response.text}")
            return False
            
    except requests.exceptions.Timeout:
        print("❌ Connection timeout!")
        print()
        print("Possible issues:")
        print("  • Network connectivity problems")
        print("  • Firewall blocking requests")
        print("  • Azure service outage")
        return False
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def main():
    print()
    
    # Check environment
    if not check_environment():
        sys.exit(1)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Test connection
    if not test_connection():
        sys.exit(1)
    
    print()
    print("=" * 60)
    print("✓ ALL CHECKS PASSED!")
    print("=" * 60)
    print()
    print("You're ready to generate images!")
    print()
    print("Try:")
    print('  python generate_azure.py "a beautiful sunset over mountains"')
    print()


if __name__ == "__main__":
    main()
