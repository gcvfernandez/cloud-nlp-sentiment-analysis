# Customer Review Sentiment Analysis

A small Flask app that reads a JSON file of customer reviews, scores each one with the **Google Cloud Natural Language API**, and sums them up as one overall verdict: positive, negative, mixed or neutral.

Built as a hands-on exercise with Google Cloud's NLP service: upload a file, get a per-review breakdown and an overall read on how customers feel.

## How it works

1. You upload a `.json` file of reviews in the browser.
2. Each review is sent to the Natural Language API's `analyzeSentiment` endpoint, which returns:
   - **score**, from -1.0 (negative) to 1.0 (positive)
   - **magnitude**, how strongly that feeling is expressed
3. The page lists every review with its score and magnitude, colour-coded positive, negative or neutral.
4. The scores are averaged into an overall score and a summary:

   | Average score | Summary |
   | --- | --- |
   | above 0.8 | Positive Reviews |
   | below -0.6 | Negative Reviews |
   | exactly 0 | Mixed Reviews |
   | anything else | Neutral Reviews |

## Input format

An array of objects with a `review` field. A sample is included as [`reviews.json`](reviews.json):

```json
[
  {"review": "This product is amazing! I love it."},
  {"review": "Not great, it broke after one use."},
  {"review": "Good value for money. Works as expected."}
]
```

## Run it locally

You need Python 3.9+ and a Google Cloud API key with the **Cloud Natural Language API** enabled.

```bash
git clone https://github.com/gcvfernandez/cloud-nlp-sentiment-analysis.git
cd cloud-nlp-sentiment-analysis
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
echo "API_KEY=your-google-cloud-api-key" > .env
python app.py
```

Open http://127.0.0.1:5000 and upload `reviews.json`.

`.env` is in `.gitignore`; keep your key out of the repo.

## Tech

- Python, Flask, Jinja templates
- Google Cloud Natural Language API (REST)
- SCSS for styling
