from flask import Flask, jsonify, request

from bot import FAQBot

app = Flask(__name__)  # Vercel loads this variable
bot = FAQBot()

PAGE = """<!doctype html>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>FAQ Chatbot</title>
<body style="font-family:sans-serif;max-width:600px;margin:auto;padding:16px">
<h2>Internship FAQ Chatbot</h2>
<div id="log"></div>
<form id="f"><input id="q" placeholder="Ask a question" required> <button>Send</button></form>
<script>
const log = document.getElementById("log");
const q = document.getElementById("q");
function say(text) {
  const p = document.createElement("p");
  p.textContent = text;
  log.appendChild(p);
}
document.getElementById("f").onsubmit = async (e) => {
  e.preventDefault();
  const question = q.value;
  q.value = "";
  say("You: " + question);
  try {
    const r = await fetch("/ask", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({question})
    });
    say("Bot: " + (await r.json()).answer);
  } catch {
    say("Bot: Something went wrong. Please try again.");
  }
};
</script>
"""


@app.get("/")
def home():
    return PAGE


@app.post("/ask")
def ask():
    data = request.get_json(silent=True) or {}
    return jsonify(answer=bot.answer(str(data.get("question", ""))))


if __name__ == "__main__":
    app.run(debug=True)
