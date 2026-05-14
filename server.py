from flask import Flask, request, jsonify
from emotion_detection import emotion_detector

app = Flask(__name__)

@app.route('/emotionDetector', methods=['GET'])
def detect_emotion():
    try:
        text = request.args.get('textToAnalyze')
        if not text:
            return "Invalid input! Please provide text to analyze.", 400
        
        result = emotion_detector(text)
        if result['dominant_emotion'] is None:
            return "Invalid input! Please provide valid text.", 400
        
        response_text = (f"For the given statement, the system response is 'anger': {result['anger']}, "
                         f"'disgust': {result['disgust']}, 'fear': {result['fear']}, "
                         f"'joy': {result['joy']}, 'sadness': {result['sadness']}. "
                         f"The dominant emotion is {result['dominant_emotion']}.")
        return response_text
    except Exception as e:
        return f"An error occurred: {str(e)}", 500

if __name__ == '__main__':
    app.run(debug=True)