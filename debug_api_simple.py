#!/usr/bin/env python3
"""
Simple debug test for the API
"""

import requests
import json

def test_simple_request():
    """Test a simple API request"""
    print("🔍 Testing simple API request...")
    
    # Test with basic data
    request_data = {
        "height": 175,
        "weight": 70,
        "gender": "male",
        "occasion": "casual",
        "color_preference": "blue",
        "outfit_type": "tshirt"
    }
    
    print(f"Request data: {json.dumps(request_data, indent=2)}")
    
    try:
        response = requests.post(
            "http://localhost:8000/recommend_outfit",
            json=request_data,
            timeout=10
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Headers: {dict(response.headers)}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"Response: {json.dumps(result, indent=2)}")
        else:
            print(f"Error Response: {response.text}")
            
    except Exception as e:
        print(f"Error: {e}")

def test_health_check():
    """Test if server is responsive"""
    print("🏥 Testing server health...")
    
    try:
        response = requests.get("http://localhost:8000/", timeout=5)
        print(f"Health check status: {response.status_code}")
        print(f"Health check response: {response.text}")
    except Exception as e:
        print(f"Health check error: {e}")

if __name__ == "__main__":
    test_health_check()
    test_simple_request()
