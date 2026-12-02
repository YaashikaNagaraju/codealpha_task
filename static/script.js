const chatBody = document.getElementById("chatBody");

const userInput = document.getElementById("userInput");

const suggestionsDiv = document.getElementById("suggestions");

const sendBtn = document.getElementById("sendBtn");


// Store answered FAQ IDs

let answeredQuestions = [];


// Display messages

function addMessage(message, type) {

    const messageDiv = document.createElement("div");

    messageDiv.classList.add(type);

    messageDiv.textContent = message;

    chatBody.appendChild(messageDiv);

    chatBody.scrollTop = chatBody.scrollHeight;

}


// Load suggested questions

async function loadSuggestions() {

    try {

        const answered = answeredQuestions.join(",");

        const response = await fetch(
            `/api/suggestions?answered_ids=${answered}`
        );

        const data = await response.json();

        suggestionsDiv.innerHTML = "";

        if (data.suggestions.length === 0) {

            suggestionsDiv.textContent =
                "You've explored all the suggested FAQs!";

            return;

        }


        data.suggestions.forEach(item => {

            const button = document.createElement("button");

            button.textContent = item.question;

            // Clicking puts question in input box

            button.onclick = function() {

                userInput.value = item.question;

                userInput.focus();

            };

            suggestionsDiv.appendChild(button);

        });

    }

    catch(error) {

        console.error("Suggestion error:", error);

    }

}


// Send user message

async function sendMessage() {

    const question = userInput.value.trim();

    if (question === "") {

        return;

    }


    // Display user question

    addMessage(question, "user-message");

    userInput.value = "";

    sendBtn.disabled = true;


    try {

        // Send question to Flask backend

        const response = await fetch("/api/ask", {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                question: question

            })

        });


        const data = await response.json();


        // Display chatbot answer

        addMessage(data.answer, "bot-message");


        // Store answered question ID

        if (

            data.matched_id !== null &&

            !answeredQuestions.includes(data.matched_id)

        ) {

            answeredQuestions.push(data.matched_id);

        }


        // Load new suggestions

        await loadSuggestions();

    }

    catch(error) {

        addMessage(
            "Something went wrong. Please try again.",
            "bot-message"
        );

        console.error(error);

    }

    finally {

        sendBtn.disabled = false;

        userInput.focus();

    }

}


// Send using Enter key

userInput.addEventListener("keydown", function(event) {

    if (event.key === "Enter") {

        sendMessage();

    }

});


// Load initial suggestions

loadSuggestions();