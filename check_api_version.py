#!/usr/bin/env python3
"""
Check Azure OpenAI API Version Compatibility
Helps you find the right API version for your Azure resource
"""

import os
import requests
import json


def test_api_versions(api_key, endpoint):
    """
    Test common API versions to see which ones work
    """
    print("=" * 70)
    print("AZURE OPENAI API VERSION CHECKER")
    print("=" * 70)
    print()
    print(f"Testing endpoint: {endpoint}")
    print()
    
    # Common API versions to test (newest first)
    versions_to_test = [
        ("2024-02-01", "GA - Feb 2024 stable"),
        ("2024-02-15-preview", "Preview - Feb 2024"),
        ("2023-12-01-preview", "Preview - Dec 2023"),
        ("2023-10-01-preview", "Preview - Oct 2023"),
        ("2023-09-01-preview", "Preview - Sep 2023"),
        ("2023-06-01-preview", "Preview - Jun 2023 (legacy)"),
    ]
    
    working_versions = []
    
    print("Testing API versions...")
    print()
    
    for version, description in versions_to_test:
        try:
            # Try to list deployments with this version
            url = f"{endpoint.rstrip('/')}/openai/deployments"
            headers = {"api-key": api_key}
            params = {"api-version": version}
            
            response = requests.get(
                url, 
                headers=headers, 
                params=params, 
                timeout=10
            )
            
            if response.status_code == 200:
                print(f"✅ {version:<25} {description} - WORKS")
                working_versions.append(version)
            elif response.status_code == 404:
                print(f"⚠️  {version:<25} {description} - Not supported")
            else:
                print(f"❌ {version:<25} {description} - Error {response.status_code}")
                
        except requests.exceptions.Timeout:
            print(f"⏱️  {version:<25} {description} - Timeout")
        except Exception as e:
            print(f"❌ {version:<25} {description} - {str(e)[:30]}")
    
    print()
    print("=" * 70)
    
    if working_versions:
        recommended = working_versions[0]
        print(f"✅ RECOMMENDED VERSION: {recommended}")
        print()
        print("Set it as default:")
        print()
        print(f'  export AZURE_OPENAI_API_VERSION="{recommended}"')
        print()
        print("Or use it in your script:")
        print()
        print(f'  python generate_azure.py "prompt" --api-version {recommended}')
        print()
        
        # Show all working versions
        if len(working_versions) > 1:
            print(f"Other working versions: {', '.join(working_versions[1:])}")
            print()
    else:
        print("❌ No working API versions found!")
        print()
        print("Possible issues:")
        print("  • Check your API key is correct")
        print("  • Verify endpoint URL is correct")
        print("  • Ensure Azure OpenAI resource is active")
        print("  • Check if you have DALL-E deployment created")
        print()
    
    print("=" * 70)
    
    return working_versions


def main():
    print()
    
    # Get credentials
    api_key = os.getenv("AZURE_OPENAI_KEY")
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    
    if not api_key:
        print("❌ AZURE_OPENAI_KEY environment variable not set")
        print()
        print("Set it with:")
        print('  export AZURE_OPENAI_KEY="your-key-here"')
        print()
        return 1
    
    if not endpoint:
        print("❌ AZURE_OPENAI_ENDPOINT environment variable not set")
        print()
        print("Set it with:")
        print('  export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"')
        print()
        return 1
    
    # Test versions
    working = test_api_versions(api_key, endpoint)
    
    return 0 if working else 1


if __name__ == "__main__":
    exit(main())
