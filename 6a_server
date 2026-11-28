from flask import Flask
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("just do it")

@app.route("/emotionDetector")
def emotionDetector():
    return emotion_detector(request.args.get("textToAnalyze"))
    
if __name__ == "__main__":
   app.run(debug=True)     