# Cyber Safety Awareness Chatbot

A lightweight Python, NLP, and Flask web app that teaches beginner-friendly cyber safety concepts such as phishing, malware, password security, safe browsing, social engineering, device security, and software updates.

## Features

- Flask backend with `/chat` REST API
- JSON-based cyber safety knowledge base
- NLP preprocessing with tokenization, stop-word removal, and optional NLTK stemming
- Rule-based intent classification with confidence scoring
- Responsive messaging-style frontend
- Typing animation and optional browser voice input
- Graceful fallback for unknown questions

## Project Structure

```text
.
├── app.py
├── model.py
├── intents.json
├── requirements.txt
├── templates/
│   └── index.html
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

## Setup

1. Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the Flask app:

```bash
python app.py
```

4. Open the app:

```text
http://127.0.0.1:5000
```

## How It Works

1. The user types a cyber safety question in the web interface.
2. JavaScript sends the message to the Flask `/chat` endpoint.
3. `model.py` preprocesses the input using tokenization and stemming.
4. The chatbot compares the processed query with intent patterns and keywords from `intents.json`.
5. Flask returns a JSON response with the detected intent, confidence score, answer, and practical tips.
6. The frontend displays the response like a real chat message.

## Sample Test Queries

- What is phishing?
- How do I create a strong password?
- Someone sent me a suspicious link. What should I do?
- Why are software updates important?
- How can I secure my phone?
- What is social engineering?
- My laptop is acting strange after downloading a file.

## Future Scope

- Add TF-IDF + Logistic Regression training
- Add multilingual responses
- Store chat analytics in SQLite
- Add personalized learning progress
- Integrate cybersecurity reputation APIs for URLs and files
