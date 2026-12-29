
from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Load trained model
model = joblib.load("fake_news_model.pkl")

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        news = request.form["news"]

        prediction = model.predict([news])[0]

        result = prediction

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
