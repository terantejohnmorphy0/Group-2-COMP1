from flask import Flask, render_template
import json
from pathlib import Path
import re

app = Flask(__name__)

# Automatically detect links in texts and convert it to hyperlinks
@app.template_filter('linkify')
def linkify(text):
	url_pattern = r'https?://[^\s]+'
	
	return re.sub(url_pattern,r'<a href="\g<0>" target="_blank"rel="noopener noreferrer">\g<0></a>',text)

# Home
@app.route("/")
def home():
    return render_template("home.html")

# FAQs
@app.route("/faqs")
def faqs():
    
    file_path = Path(__file__).parent/'information' / 'faqs.json' 
    
    with open(file_path, 'r', encoding='utf-8')as file:
    	data = json.load(file)
    	
    	faq = data['faqs']
    	
    return render_template('faqs.html',faq = faq)

# Guide
@app.route("/guide")
def guide():
    return render_template("guide.html")

# Government Contributions/Statutory
@app.route("/gov_contributions")
def gov_contributions():
    
    file_path = Path(__file__).parent/'information' / 'gov_contributions.json'
    
    with open(file_path, 'r', encoding='utf-8') as file:
    	data = json.load(file)
    	
    gov_cont_data = data['government_memberships']
    
    return render_template('gov_contributions.html',gov_cont_data = gov_cont_data)

# Government Issued IDs
@app.route("/gov_issued_ids")
def gov_issued_ids():

    file_path = Path(__file__).parent / 'information' / 'gov_issued_ids.json'

    with open(file_path, 'r', encoding='utf-8') as file:
        data = json.load(file)

    gov_iss_data = data['government_ids']

    return render_template('gov_issued_ids.html',gov_iss_data=gov_iss_data)

# Documents
@app.route("/documents")
def documents():
    
    file_path = Path(__file__).parent/'information' / 'documents.json'
    
    with open(file_path, 'r', encoding='utf-8')as file:
    	data = json.load(file)
    	
    	doc = data['certificates_and_clearances']

    return render_template('documents.html',doc=doc)

if __name__ == "__main__":
    app.run(debug=True)