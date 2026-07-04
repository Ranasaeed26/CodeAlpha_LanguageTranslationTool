from flask import Flask, render_template, request
from deep_translator import GoogleTranslator

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    translated_text = ""

    if request.method == "POST":
        text = request.form["text"].strip()
        source = request.form["source"]
        target = request.form["target"]

        if text:
            translated_text = GoogleTranslator(
                source=source,
                target=target
            ).translate(text)
        else:
            translated_text = "⚠️ Please enter some text to translate."

    return render_template(
        "index.html",
        translated_text=translated_text
    )

if __name__ == "__main__":
    app.run(debug=True)