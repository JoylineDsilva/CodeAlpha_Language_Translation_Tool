from flask import Flask, render_template, request
from googletrans import Translator, LANGUAGES

app = Flask(__name__)
translator = Translator()
lang_map = dict(sorted(LANGUAGES.items(), key=lambda x: x[1]))

@app.route("/", methods=["GET", "POST"])
def index():
    translated_text = ""
    if request.method == "POST":
        src_lang = request.form["source_lang"]
        tgt_lang = request.form["target_lang"]
        input_text = request.form["input_text"]
        if input_text.strip():
            try:
                src_lang = None if src_lang == "auto" else src_lang
                translated = translator.translate(input_text, src=src_lang, dest=tgt_lang)
                translated_text = translated.text
            except Exception as e:
                translated_text = f"Error: {str(e)}"
    return render_template("index.html", languages=lang_map, translated_text=translated_text)

if __name__ == "__main__":
    app.run(debug=True)
