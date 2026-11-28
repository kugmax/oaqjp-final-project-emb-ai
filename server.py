"""App to finish course"""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("just do it")

@app.route("/")
def home():
    """Home page"""
    return render_template("index.html")

@app.route("/emotionDetector")
def detect_emotion():
    """Endpoint to detect emotions"""
    detected = emotion_detector(request.args.get("textToAnalyze"))
    if detected['dominant_emotion'] is None:
        return "Invalid text! Please try again!"

    resp = {
        "joy" : detected['joy'],
        "anger": detected['anger'],
        "disgust": detected['disgust'],
        "sadness": detected['sadness'],
        "fear": detected['fear'],
        "dominant_emotion": detected['dominant_emotion']
    }

    return resp

if __name__ == "__main__":
    app.run(debug=True)
