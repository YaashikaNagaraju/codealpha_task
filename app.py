
from flask import Flask, render_template, request, jsonify
import json
import re
import os

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from nltk.corpus import stopwords
import nltk

app = Flask(__name__)

# Download NLTK stopwords
try:
    stop_words = set(stopwords.words("english"))
except LookupError:
    nltk.download("stopwords")
    stop_words = set(stopwords.words("english"))


# Load FAQ data
with open("faq.json", "r", encoding="utf-8") as file:
    faqs = json.load(file)


# Basic synonym expansion to handle different wording
synonyms = {
    "timings": "time hours schedule",
    "timing": "time hours schedule",
    "start": "begin opening",
    "close": "end closing",
    "fees": "fee payment tuition",
    "payment": "fees accounts",
    "admission": "enrollment joining",
    "join": "admission enrollment",
    "transport": "bus transportation",
    "bus": "transport transportation",
    "hostel": "accommodation residence",
    "scholarship": "financial aid funding",
    "placement": "job career recruitment",
    "internship": "training work experience",
    "books": "library reading",
    "exam": "examination test",
    "results": "marks grades",
    "teacher": "faculty staff",
    "canteen": "food cafeteria",
    "wifi": "internet connectivity"
}


# Text preprocessing
def preprocess(text):

    text = text.lower()

    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)

    words = text.split()

    words = [
        word for word in words
        if word not in stop_words
    ]

    expanded_words = []

    for word in words:
        expanded_words.append(word)

        if word in synonyms:
            expanded_words.extend(
                synonyms[word].split()
            )

    return " ".join(expanded_words)


# Prepare FAQ questions
questions = [
    faq["question"] for faq in faqs
]

processed_questions = [
    preprocess(question) for question in questions
]


# TF-IDF vectorizer
vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    analyzer="word",
    sublinear_tf=True
)

faq_vectors = vectorizer.fit_transform(
    processed_questions
)


# Suggest unanswered questions
def get_suggestions(answered_ids, limit=4):

    suggestions = []

    for index, faq in enumerate(faqs):

        if index not in answered_ids:

            suggestions.append({
                "id": index,
                "question": faq["question"]
            })

        if len(suggestions) == limit:
            break

    return suggestions


# Home page
@app.route("/")
def home():

    return render_template("index.html")


# Get suggested questions
@app.route("/api/suggestions", methods=["GET"])
def suggestions():

    answered_ids = request.args.get(
        "answered_ids", ""
    )

    if answered_ids:
        answered_ids = [
            int(x) for x in answered_ids.split(",")
            if x.strip().isdigit()
        ]
    else:
        answered_ids = []

    return jsonify({
        "suggestions": get_suggestions(answered_ids)
    })


# Chatbot response
@app.route("/api/ask", methods=["POST"])
def ask():

    data = request.get_json()

    user_question = data.get("question", "").strip()

    if not user_question:

        return jsonify({
            "answer": "Please enter a question.",
            "matched_id": None
        })

    # Preprocess user question
    processed_input = preprocess(user_question)

    # Convert question into TF-IDF vector
    user_vector = vectorizer.transform([
        processed_input
    ])

    # Calculate cosine similarity
    similarity_scores = cosine_similarity(
        user_vector,
        faq_vectors
    )

    best_match = similarity_scores.argmax()

    best_score = similarity_scores[0][best_match]

    # Minimum matching score
    threshold = 0.15

    if best_score >= threshold:

        answer = faqs[best_match]["answer"]

        matched_id = int(best_match)

    else:

        answer = (
            "Sorry, I couldn't understand your question. "
            "Please try asking differently or contact "
            "the college administration for assistance."
        )

        matched_id = None

    return jsonify({

        "answer": answer,

        "matched_id": matched_id,

        "similarity": round(float(best_score), 3)

    })


if __name__ == "__main__":

    app.run(debug=True)