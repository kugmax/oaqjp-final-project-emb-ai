import requests;
import json;

# URL: 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
# Headers: {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
# Input json: { "raw_document": { "text": text_to_analyze } }

ed_url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
ed_h = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}

def emotion_detector(text_to_analyze):
    body = { "raw_document": { "text": text_to_analyze } }

    response = requests.post(ed_url, json=body, headers=ed_h)
    
    if (response.status_code == 400):
        return {
            'anger': None, 
            'disgust': None, 
            'fear': None, 
            'joy': None, 
            'sadness': None, 
            'dominant_emotion': None
        }

    emotions = response.json()["emotionPredictions"][0]["emotion"]
    
    dominant_emotion_key = max(emotions, key=emotions.get)
    
    emotions['dominant_emotion'] = dominant_emotion_key
    print(emotions)
    return emotions

  