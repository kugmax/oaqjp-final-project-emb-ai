"""App to finish course"""

from flask import Flask, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("just do it")

@app.route("/emotionDetector")
def detect_emotion():
    """Endpoint to detect emotions"""
    detected = emotion_detector(request.args.get("textToAnalyze"))
    if detected['dominant_emotion'] is None:
        return "Invalid text! Please try again!"
    return detected

if __name__ == "__main__":
    app.run(debug=True)
