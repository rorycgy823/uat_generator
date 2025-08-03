#!/usr/bin/env python3
"""
Test script for UAT Generator applications
Tests both Windows and CDSW versions
"""

import requests
import json
import time
import sys

def test_application(base_url, app_name):
    """Test an application instance"""
    print(f"\n🧪 Testing {app_name} at {base_url}")
    
    # Test 1: Health check
    try:
        response = requests.get(f"{base_url}/", timeout=10)
        if response.status_code == 200:
            print("✅ Health check passed")
            data = response.json()
            print(f"   Environment: {data.get('environment', 'unknown')}")
            print(f"   Mode: {data.get('mode', 'unknown')}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False
    
    # Test 2: System status
    try:
        response = requests.get(f"{base_url}/system_status", timeout=10)
        if response.status_code == 200:
            print("✅ System status check passed")
        else:
            print(f"❌ System status failed: {response.status_code}")
    except Exception as e:
        print(f"⚠️ System status warning: {e}")
    
    # Test 3: UAT generation
    test_story = "As a registered user, I want to log into the system using my email and password so that I can access my personal dashboard."
    
    try:
        response = requests.post(
            f"{base_url}/generate_uat",
            headers={"Content-Type": "application/json"},
            json={"user_story": test_story},
            timeout=30
        )
        
        if response.status_code == 200:
            print("✅ UAT generation passed")
            data = response.json()
            
            # Validate response structure
            required_fields = ["test_cases", "configuration", "processed_story"]
            missing_fields = [field for field in required_fields if field not in data]
            
            if missing_fields:
                print(f"⚠️ Missing fields: {missing_fields}")
            else:
                print("✅ Response structure validated")
                print(f"   Test cases generated: {len(data['test_cases'].split('Test Case'))}")
                print(f"   Quality score: {data.get('quality_score', 'N/A')}")
                
                # Check if configuration is valid YAML
                try:
                    import yaml
                    yaml.safe_load(data['configuration'])
                    print("✅ Configuration YAML is valid")
                except:
                    print("⚠️ Configuration YAML validation failed")
        else:
            print(f"❌ UAT generation failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ UAT generation error: {e}")
        return False
    
    print(f"✅ {app_name} tests completed successfully")
    return True

def main():
    """Main test function"""
    print("🚀 UAT Generator Application Test Suite")
    print("=" * 50)
    
    # Test configurations
    test_configs = [
        {
            "name": "Windows Application",
            "url": "http://127.0.0.1:8000",
            "description": "Local Windows development version"
        },
        {
            "name": "CDSW Application", 
            "url": "http://127.0.0.1:8090",
            "description": "CDSW production version"
        }
    ]
    
    results = {}
    
    for config in test_configs:
        print(f"\n📋 {config['description']}")
        print("-" * 40)
        
        # Check if application is running
        try:
            response = requests.get(config["url"], timeout=5)
            if response.status_code == 200:
                results[config["name"]] = test_application(config["url"], config["name"])
            else:
                print(f"❌ {config['name']} is not responding")
                results[config["name"]] = False
        except requests.exceptions.ConnectionError:
            print(f"⚠️ {config['name']} is not running at {config['url']}")
            print(f"   To start: python {'app_windows.py' if 'Windows' in config['name'] else 'app_cdsw.py'}")
            results[config["name"]] = None
        except Exception as e:
            print(f"❌ Error connecting to {config['name']}: {e}")
            results[config["name"]] = False
    
    # Summary
    print("\n📊 Test Summary")
    print("=" * 50)
    
    for app_name, result in results.items():
        if result is True:
            print(f"✅ {app_name}: All tests passed")
        elif result is False:
            print(f"❌ {app_name}: Tests failed")
        else:
            print(f"⚠️ {app_name}: Not running")
    
    # Overall result
    passed_tests = sum(1 for result in results.values() if result is True)
    total_apps = len([r for r in results.values() if r is not None])
    
    if total_apps == 0:
        print("\n⚠️ No applications are currently running")
        print("Start applications with:")
        print("  Windows: python app_windows.py")
        print("  CDSW: python app_cdsw.py")
        return 1
    elif passed_tests == total_apps:
        print(f"\n🎉 All {total_apps} applications passed testing!")
        return 0
    else:
        print(f"\n⚠️ {passed_tests}/{total_apps} applications passed testing")
        return 1

if __name__ == "__main__":
    sys.exit(main())
