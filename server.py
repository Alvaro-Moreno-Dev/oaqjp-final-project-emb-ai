"""Flask web server for emotion detection using the EmotionDetection package."""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")


@app.route("/emotionDetector")
def sent_analyzer():
    """Analyze emotion for the text provided via query parameter."""
    text_to_analyze = request.args.get("textToAnalyze")
    response = emotion_detector(text_to_analyze)

    if response["dominant_emotion"] is None:
        return "¡Texto inválido! ¡Por favor, intenta de nuevo!"

    anger = response["anger"]
    disgust = response["disgust"]
    fear = response["fear"]
    joy = response["joy"]
    sadness = response["sadness"]
    dominant_emotion = response["dominant_emotion"]

    return (
        f"Para la declaración dada, la respuesta del sistema es 'anger': "
        f"{anger}, 'disgust': {disgust}, 'fear': {fear}, 'joy': {joy} y "
        f"'sadness': {sadness}. La emoción dominante es {dominant_emotion}."
    )


@app.route("/")
def render_index_page():
    """Render the main web application page."""
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    