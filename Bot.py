import requests
import json

# --- CONFIGURE THESE (students will replace with instructor-provided values) ---
VISION_ENDPOINT = "https://cv-lab2025.cognitiveservices.azure.com/"
VISION_KEY = "2lfBGssu800n51BtGR6MqO1KPfMFot03VMPtdwAqWvxr1KBcLwiOJQQJ99BKACYeBjFXJ3w3AAAFACOGVXBk"

def analyze_image(image_url):
    headers = {
        'Ocp-Apim-Subscription-Key': VISION_KEY,
        'Content-Type': 'application/json'
    }
    params = {'visualFeatures': 'Description,Objects,Tags'}
    data = {'url': image_url}
    
    try:
        response = requests.post(
            VISION_ENDPOINT + "vision/v3.2/analyze",
            headers=headers,
            params=params,
            json=data
        )
        response.raise_for_status()
        result = response.json()
        
        description = result['description']['captions'][0]['text']
        confidence = result['description']['captions'][0]['confidence']
        return f"I see: '{description}' (Confidence: {float(confidence)*100:.1f}%)"
    except Exception as e:
        return f"Error analyzing image: {str(e)}"