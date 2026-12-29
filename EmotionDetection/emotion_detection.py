"""Detect emotions using Watson NLP."""
import json
import requests

URL = ("https://sn-watson-emotion.labs.skills.network/v1/"
       "watson.runtime.nlp.v1/NlpService/EmotionPredict")
HEADERS = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}


def emotion_detector(text_to_analyze):
    """Return five scores and the dominant emotion."""
    payload = {"raw_document": {"text": text_to_analyze}}
    response = requests.post(URL, headers=HEADERS, json=payload, timeout=15)
    if response.status_code == 400 or not text_to_analyze.strip():
        return dict.fromkeys(("anger", "disgust", "fear", "joy", "sadness", "dominant_emotion"))
    response.raise_for_status()
    data = json.loads(response.text)
    emotions = data["emotionPredictions"][0]["emotion"]
    scores = {key: emotions[key] for key in ("anger", "disgust", "fear", "joy", "sadness")}
    scores["dominant_emotion"] = max(scores, key=scores.get)
    return scores
