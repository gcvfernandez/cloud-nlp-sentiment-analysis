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

        # Calculate overall sentiment
        overall_score = total_score / total_reviews if total_reviews else 0

        return render_template('index.html', results=results, number_of_reviews=total_reviews, overall_score=overall_score)

    return render_template('index.html', results=None)

if __name__ == '__main__':
    app.run(debug=True)
