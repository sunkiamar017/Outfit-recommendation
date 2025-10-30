#!/usr/bin/env python3
"""
Test script to verify frontend-backend connection
"""

import requests
import json

# Backend URL
BACKEND_URL = "https://outfit-recommendation-ild7.onrender.com"

def test_backend_health():
    """Test if backend is healthy"""
    print("🔍 Testing backend health...")
    try:
        response = requests.get(f"{BACKEND_URL}/health", timeout=10)
        if response.status_code == 200:
            print("✅ Backend is healthy")
            print(f"Response: {response.json()}")
            return True
        else:
            print(f"❌ Backend health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Backend connection failed: {e}")
        return False

def test_recommendation_endpoint():
    """Test the recommendation endpoint"""
    print("\n🔍 Testing recommendation endpoint...")
    
    test_data = {
        "height": 170,
        "weight": 70,
        "gender": "male",
        "occasion": "casual",
        "color_preference": "blue",
        "outfit_type": "shirt"
    }
    
    try:
        response = requests.post(
            f"{BACKEND_URL}/recommend_outfit",
            json=test_data,
            headers={"Content-Type": "application/json"},
            timeout=30
        )
        
        if response.status_code == 200:
            print("✅ Recommendation endpoint working")
            recommendations = response.json()
            print(f"Number of recommendations: {len(recommendations)}")
            
            if recommendations:
                print("\n📋 Sample recommendation:")
                outfit = recommendations[0]
                print(f"Outfit ID: {outfit['outfit_id']}")
                print(f"Score: {outfit['score']:.2f}")
                print(f"Description: {outfit['description']}")
                
                if outfit['topwear']:
                    print(f"Topwear: {outfit['topwear']['product_name']} ({outfit['topwear']['baseColour']})")
                if outfit['bottomwear']:
                    print(f"Bottomwear: {outfit['bottomwear']['product_name']} ({outfit['bottomwear']['baseColour']})")
                if outfit['footwear']:
                    print(f"Footwear: {outfit['footwear']['product_name']} ({outfit['footwear']['baseColour']})")
            
            return True
        else:
            print(f"❌ Recommendation endpoint failed: {response.status_code}")
            print(f"Error: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Recommendation endpoint error: {e}")
        return False

def test_cors():
    """Test CORS configuration"""
    print("\n🔍 Testing CORS configuration...")
    
    try:
        response = requests.options(
            f"{BACKEND_URL}/recommend_outfit",
            headers={
                "Origin": "http://localhost:3000",
                "Access-Control-Request-Method": "POST",
                "Access-Control-Request-Headers": "Content-Type"
            },
            timeout=10
        )
        
        if response.status_code == 200:
            print("✅ CORS preflight request successful")
            
            # Check CORS headers
            headers = response.headers
            if 'Access-Control-Allow-Origin' in headers:
                print(f"✅ Access-Control-Allow-Origin: {headers['Access-Control-Allow-Origin']}")
            else:
                print("⚠️  Access-Control-Allow-Origin header not found")
                
            if 'Access-Control-Allow-Methods' in headers:
                print(f"✅ Access-Control-Allow-Methods: {headers['Access-Control-Allow-Methods']}")
            else:
                print("⚠️  Access-Control-Allow-Methods header not found")
                
            return True
        else:
            print(f"❌ CORS preflight failed: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ CORS test error: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Testing Frontend-Backend Connection")
    print("=" * 50)
    
    tests = [
        ("Backend Health", test_backend_health),
        ("Recommendation Endpoint", test_recommendation_endpoint),
        ("CORS Configuration", test_cors)
    ]
    
    results = []
    for test_name, test_func in tests:
        result = test_func()
        results.append((test_name, result))
    
    print("\n" + "=" * 50)
    print("📊 Test Results Summary:")
    print("=" * 50)
    
    all_passed = True
    for test_name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status}: {test_name}")
        if not passed:
            all_passed = False
    
    print("\n" + "=" * 50)
    if all_passed:
        print("🎉 All tests passed! Frontend-backend connection is ready.")
        print("\n📝 Next steps:")
        print("1. Deploy your frontend to Vercel/Netlify")
        print("2. Update frontend API URL if needed")
        print("3. Test the complete application")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
    
    print("=" * 50)

if __name__ == "__main__":
    main()
