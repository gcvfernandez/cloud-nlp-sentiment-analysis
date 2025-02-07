from flask import Flask, render_template, request
from dotenv import load_dotenv
import os
import requests
import json

app = Flask(__name__)

load_dotenv()

API_KEY=os.getenv('API_KEY')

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
        text = request.form['text']
        paragraphs = text.split('\n')  # Split text into paragraphs
        results = []

        for paragraph in paragraphs:
            if paragraph.strip():  # Avoid empty paragraphs
                score, magnitude = analyze_sentiment(paragraph)
                results.append({
                    'paragraph': paragraph,
                    'score': score,
                    'magnitude': magnitude
                })

        return render_template('index.html', results=results, text=text)

    return render_template('index.html', results=None)

if __name__ == '__main__':
    app.run(debug=True)
