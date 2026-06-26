from flask import Flask, render_template, request
from transformers import pipeline
from pymongo import MongoClient
from datetime import datetime

app = Flask(__name__)

client = MongoClient("mongodb://localhost:27017/")
db = client["sentiment_db"]
collection = db["results"]

sentiment_pipeline = pipeline("sentiment-analysis")

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    history = list(collection.find().sort("timestamp", -1).limit(10))

    if request.method == "POST":
        text = request.form.get("text")

        if text:
            output = sentiment_pipeline(text)[0]
            label = output["label"]
            score = round(output["score"] * 100, 2)

            if label == "POSITIVE":
                emoji = "😊"
                color = "green"
            else:
                emoji = "😞"
                color = "red"

            result = {
                "text": text,
                "label": label,
                "score": score,
                "emoji": emoji,
                "color": color
            }

            collection.insert_one({
                "text": text,
                "label": label,
                "score": score,
                "timestamp": datetime.now()
            })

            history = list(collection.find().sort("timestamp", -1).limit(10))

    return render_template("index.html", result=result, history=history)

if __name__ == "__main__":
    app.run(debug=True)