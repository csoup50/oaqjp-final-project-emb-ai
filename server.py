"""Serve the Watson emotion detection application."""
from flask import Flask, render_template, request
from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.route("/")
def index():
    """Show the feedback form."""
    return render_template("index.html")


@app.route("/emotionDetector")
def emotion_detector_route():
    """Format the five scores and the dominant emotion."""
    text_to_analyze = request.args.get("textToAnalyze", "")
    result = emotion_detector(text_to_analyze)
    dominant = result["dominant_emotion"]
    if dominant is None:
        return "Invalid text! Please try again!"
    labels = ("anger", "disgust", "fear", "joy", "sadness")
    parts = [f"'{key}': {result[key]}" for key in labels]
    details = ", ".join(parts[:-1]) + " and " + parts[-1]
    return (f"For the given statement, the system response is {details}. "
            f"The dominant emotion is {dominant}.")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
