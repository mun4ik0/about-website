import json
from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "your_secret_key_here"

with open("locales.json", "r", encoding="utf-8") as f:
    LOCALES = json.load(f)


@app.route("/", methods=["GET", "POST"])
def index():
    lang = request.args.get("lang")
    if lang in LOCALES:
        session["lang"] = lang
    else:
        lang = session.get("lang", "ru")

    if request.method == "POST":
        email = request.form.get("email").replace('.','_').replace('/','_')
        text = request.form.get("text")
        if email and text:
            print(f"Новое сообщение от {email}: {text}")
            with open(f"{email}.txt", 'w', encoding='utf-8') as file:
                file.write(text)
            return redirect(url_for("index"))

    return render_template("index.html", t=LOCALES[lang], lang=lang)


if __name__ == "__main__":
    app.run(debug=True)
