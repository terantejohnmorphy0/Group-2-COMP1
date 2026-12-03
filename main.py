from flask import Flask, render_template
import json

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")
    
@app.route("/guide")
def guide():
    return render_template("guide.html")
    
@app.route("/gov_contributions")
def gov_contributions():
    return render_template("/gov_contributions.html")
   
@app.route("/gov_issued_ids")
def gov_issued_ids():
    return render_template("/gov_issued_ids.html")

@app.route("/documents")
def documents():
    
    return render_template("documents.html")
    
    
if __name__ == "__main__":
	app.run(debug=True)