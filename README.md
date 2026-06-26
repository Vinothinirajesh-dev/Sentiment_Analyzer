# 🤖 AI-Based Sentiment Analyzer

An AI-powered sentiment analysis web application that analyzes social media posts, product reviews, and any text to determine user sentiment using Hugging Face Transformers.

---

## 🚀 Features

- 🤖 AI-powered sentiment analysis using Hugging Face Transformers
- 😊 Detects Positive / Negative sentiment with confidence score
- 📊 Visual confidence score bar for each analysis
- 🗄️ Stores all analysis results in MongoDB database
- 📜 Shows last 10 analysis history
- 🌐 Clean and responsive web interface built with Flask

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Hugging Face Transformers | AI sentiment analysis model |
| Flask | Web application framework |
| MongoDB | Database to store analysis results |
| PyMongo | Python driver for MongoDB |
| HTML/CSS | Frontend user interface |

---

## 📁 Project Structure

```
sentiment_analyzer/
│
├── app.py               # Main Flask application
└── templates/
        └── index.html   # Frontend web interface
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/Vinothinirajesh-dev/Sentiment_Analyzer.git
cd Sentiment_Analyzer
```

### 2. Install required libraries
```bash
pip install flask transformers torch pymongo
```

### 3. Make sure MongoDB is running
- Download and install MongoDB from **mongodb.com**
- Make sure MongoDB service is running on port **27017**

### 4. Run the application
```bash
python app.py
```

### 5. Open in browser
```
http://127.0.0.1:5000
```

---

## 📊 How to Use

1. Open the app in your browser
2. Enter any **text, review, or tweet** in the text box
3. Click **"Analyze Sentiment"** button
4. View the **sentiment result** (Positive/Negative) with confidence score
5. Check the **history section** for previous analyses

---

## 💡 Example Inputs

| Text | Expected Result |
|---|---|
| "I love this product! It works perfectly!" | 😊 POSITIVE |
| "This is the worst experience I ever had!" | 😞 NEGATIVE |
| "The movie was absolutely amazing!" | 😊 POSITIVE |
| "Terrible service, very disappointing." | 😞 NEGATIVE |

---

## 🧠 AI Model Used

This project uses **distilbert-base-uncased-finetuned-sst-2-english** from Hugging Face:
- Lightweight and fast sentiment analysis model
- Fine-tuned on SST-2 (Stanford Sentiment Treebank) dataset
- Achieves high accuracy on sentiment classification tasks

---

## 👨‍💻 Author

**Vinothini Rajesh**

---

## 🙏 Acknowledgements

- [Hugging Face](https://huggingface.co/) for the Transformers library and AI model
- [Flask](https://flask.palletsprojects.com/) for the web framework
- [MongoDB](https://www.mongodb.com/) for the database
- Codec Technologies for the internship opportunity
