import random
from flask import Flask, render_template, jsonify

app = Flask(__name__)

Fortune_List=[
    "The spirits are very happy today! They will do their best to shower you with good fortune.",
    "The spirits are in good humor today. I think you'll have a little extra luck.",
    "The spirits feel neutral today. The day is in your hands.",
    "The spirits feel absolutely neutral today.",
    "The spirits are somewhat annoyed today. Luck will not be on your side.",
    "The spirits are very displeased today. They will do their best to make your life difficult."
]

@app.route("/")
def home():
    return render_template("website.html")

@app.route("/fortune")
def fortune():
    Fortune = random.choice(Fortune_List)
    return jsonify({"fortune": Fortune})

if __name__ == "__main__":
    app.run(debug=True)