from flask import Flask, render_template, request
from model import predict_spam

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = ""

    if request.method == "POST":
        message = request.form.get("message")

        if message:
            prediction = predict_spam(message)

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)