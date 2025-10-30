import requests
import json

# Test the API with detailed error handling
def test_api():
    url = "http://localhost:8000/recommend_outfit"
    
    test_data = {
        "height": 175,
        "weight": 70,
        "gender": "male",
        "occasion": "casual",
        "color_preference": "blue",
        "outfit_type": "tshirt"
    }
    
    try:
        print("🚀 Testing API endpoint...")
        print(f"📤 URL: {url}")
        print(f"📤 Data: {json.dumps(test_data, indent=2)}")
        
        response = requests.post(url, json=test_data)
        
        print(f"📥 Status Code: {response.status_code}")
        print(f"📥 Headers: {dict(response.headers)}")
        
        if response.status_code == 500:
            print("❌ Server Error Detected")
            print(f"📥 Response Text: {response.text}")
            
            # Try to get more detailed error info
            try:
                error_json = response.json()
                print(f"📥 Error JSON: {json.dumps(error_json, indent=2)}")
            except:
                print("📥 Could not parse error as JSON")
        
        elif response.status_code == 200:
            print("✅ Success!")
            try:
                result = response.json()
                print(f"📥 Response: {json.dumps(result, indent=2)}")
            except:
                print(f"📥 Raw Response: {response.text}")
        else:
            print(f"⚠️  Unexpected status: {response.status_code}")
            print(f"📥 Response: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Connection Error - Is the backend running?")
    except Exception as e:
        print(f"❌ Unexpected error: {str(e)}")

if __name__ == "__main__":
    test_api()
