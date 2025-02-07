from flask import Flask, render_template, request
from dotenv import load_dotenv
import os
import requests
import json

app = Flask(__name__)

load_dotenv()

API_KEY = os.getenv('API_KEY')

def analyze_sentiment(text):
    url = f"https://language.googleapis.com/v1/documents:analyzeSentiment?key={API_KEY}"
    
    headers = {
        "Content-Type": "application/json"
    }

    data = {
        "document": {
            "type": "PLAIN_TEXT",
            "content": text
        }
    }

    response = requests.post(url, headers=headers, data=json.dumps(data))

    if response.status_code == 200:
        sentiment = response.json().get("documentSentiment", {})
        return sentiment.get("score", 0), sentiment.get("magnitude", 0)
    else:
        print(f"Error: {response.status_code}")
        return None, None

def get_sentiment_summary(score, magnitude):
    if score > 0.8 and magnitude > 2.0:
        return "Positive Reviews"
    elif score < -0.6 and magnitude > 2.0:
        return "Negative Reviews"
    elif score == 0 and magnitude > 2.0:
        return "Mixed Reviews"
    elif 0 < score <= 0.1 and magnitude < 1.0:
        return "Neutral Reviews"
    return "Neutral Reviews"  # Default case

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        file = request.files['file']

        # Load and parse the JSON file
        try:
            reviews_data = json.load(file)
        except Exception as e:
            return f"Error reading file: {str(e)}", 400

        results = []
        total_score = 0
        total_reviews = len(reviews_data)

        for review in reviews_data:
            text = review.get('review', '')  # Assuming each review has a 'review' field
            if text:
                score, magnitude = analyze_sentiment(text)
                results.append({
                    'review': text,
                    'score': score,
                    'magnitude': magnitude
                })
                total_score += score  # Aggregate score for overall sentiment

        # Calculate overall sentiment score
        overall_score = total_score / total_reviews if total_reviews else 0
        overall_sentiment_summary = get_sentiment_summary(overall_score, 0)  # Assume magnitude for overall score calculation is 0

        return render_template('index.html', results=results, number_of_reviews=total_reviews, overall_score=overall_score, overall_sentiment_summary=overall_sentiment_summary)

    return render_template('index.html', results=None)

if __name__ == '__main__':
    app.run(debug=True)
