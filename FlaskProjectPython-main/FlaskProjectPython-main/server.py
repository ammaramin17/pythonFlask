"""
Here we are importing flask to deploy the app.
we are also importing the package EmotionDetector,
this package contains all the logic for dealing with IBM's API
for AI emotion detection

"""
from flask import Flask,render_template,request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")

@app.route("/emotionDetector")
def emot_detector():
    """
    function to return and refactor the API's response to the webpage.

    """
    text_to_analyze=request.args.get('textToAnalyze')
    response = emotion_detector(text_to_analyze)
    anger = response['anger']
    disgust = response['disgust']
    fear = response['fear']
    joy = response['joy']
    sadness = response['sadness']
    dominant_emotion = response['dominant_emotion']
    if dominant_emotion is not None:
        return f"""For the given statement,
        the system response is 'anger': {anger}, 'disgust': {disgust}, 'fear': {fear},
        'joy': {joy} and 'sadness': {sadness}.
        The dominant emotion is {dominant_emotion}."""
    return "Invalid text! Please try again!."
@app.route("/")
def render_index_page():
    """
    function to render the index page
    
    """
    return render_template('index.html')
if __name__ == "__main__":
    app.run(host = "0.0.0.0", port = 5000)
