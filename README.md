# 🤖 College FAQ Chatbot

## 📌 Project Overview

The College FAQ Chatbot is an interactive chatbot developed using Python and Natural Language Processing (NLP).

It helps students get instant answers to frequently asked questions about college admissions, courses, fees, facilities, examinations, placements, scholarships, and other college-related information.

Users can either type their questions or select from the suggested questions. The chatbot identifies the most relevant FAQ and displays the appropriate answer.

## 🎯 Project Objectives

- To provide quick answers to common college-related questions.
- To reduce the effort required to search for college information.
- To implement Natural Language Processing techniques.
- To understand user questions even when different words are used.
- To create an interactive and user-friendly chatbot.

## ✨ Features

- Interactive chatbot interface.
- Automatic suggested questions.
- Clickable question suggestions.
- User-friendly chat input and send button.
- NLP-based question preprocessing.
- TF-IDF text vectorization.
- Cosine similarity for question matching.
- Automatic answer generation from the FAQ database.
- Different question wording support through synonym expansion.
- Previously answered FAQ questions are removed from suggestions during the current session.
- Responsive user interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web application framework |
| HTML | Webpage structure |
| CSS | User interface design |
| JavaScript | Chat interactions |
| JSON | Storing FAQ questions and answers |
| NLTK | Text preprocessing |
| Scikit-learn | TF-IDF vectorization |
| Cosine Similarity | Finding the closest matching FAQ |

## 📂 Project Structure

```text
CodeAlpha_FAQChatbot/
│
├── app.py
├── faq.json
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

### Step 2: Navigate to the Project Folder

```bash
cd CodeAlpha_FAQChatbot
```

### Step 3: Install Required Libraries

```bash
python -m pip install flask nltk scikit-learn
```

### Step 4: Run the Application

```bash
python app.py
```

### Step 5: Open in Browser

Visit:

```text
http://127.0.0.1:5000
```

The College FAQ Chatbot will open in your browser.

## 🧠 How It Works

1. The chatbot loads questions and answers from the `faq.json` file.
2. User questions are preprocessed using NLP techniques.
3. TF-IDF converts the questions into numerical vectors.
4. Cosine similarity compares the user's question with stored FAQ questions.
5. The chatbot identifies the closest matching question.
6. The corresponding answer is displayed to the user.
7. New unanswered questions are suggested for further interaction.

## 💬 Example Interaction

**User:** When does the college open?

**Chatbot:** The college operates from 9 AM to 4 PM.

**User:** Is hostel accommodation available?

**Chatbot:** Please contact the hostel office for accommodation details.

## 🚀 Future Enhancements

- Improve semantic understanding of user questions.
- Add voice-based question input.
- Support multiple languages.
- Store conversation history.
- Connect the chatbot to a college database.
- Add an administrator interface to manage FAQs.

## 👩‍💻 Developed By

**Name:** Yaashika N

**Internship:** CodeAlpha – Artificial Intelligence Internship

**Project:** Task 2 – Chatbot for FAQs

---

*This project was developed as part of the CodeAlpha Artificial Intelligence Internship.*
