from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Wazzup Beijing! Group 2 COMP1"
    