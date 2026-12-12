from flask import Flask, render_template, request
import json
from pathlib import Path
import re

app = Flask(__name__)

# Search Function
def contains_query(data, query):

    if isinstance(data, dict):
        return any(contains_query(value, query) for value in data.values())

    elif isinstance(data, list):
        return any(contains_query(item, query) for item in data)

    elif isinstance(data, str):
        return query.lower() in data.lower()

    return False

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

# Search Engine
@app.route("/search")
def search():

    query = request.args.get("query", "").strip()

    # Section ID mappings
    contribution_ids = {
        "Social Security System (SSS)": "sss",
        "Government Service Insurance System (GSIS)": "gsis",
        "Philippine Health Insurance Corporation (PhilHealth)": "philhealth",
        "Pag-IBIG Fund (Home Development Mutual Fund)": "pagibig",
        "Tax Identification Number (TIN)": "tin"
    }

    government_id_anchors = {
        "Postal Identification Card": "postal_id",
        "Philippine Passport": "philippine_passport",
        "Philippine National ID (PhilSys)": "national_id",
        "Driver's License (Non-Professional)": "drivers_license"
    }

    document_anchors = {
        "PSA Birth Certificate": "psa",
        "NBI Clearance": "nbi",
        "Police Clearance": "police_clearance",
        "Barangay Clearance": "barangay_clearance"
    }

    # Load Government Contributions
    with open(Path(__file__).parent / "information" / "gov_contributions.json", "r", encoding="utf-8") as file:
        contributions = json.load(file)["government_memberships"]

    # Load Government IDs
    with open(Path(__file__).parent / "information" / "gov_issued_ids.json", "r", encoding="utf-8") as file:
        government_ids = json.load(file)["government_ids"]

    # Load Documents
    with open(Path(__file__).parent / "information" / "documents.json", "r", encoding="utf-8") as file:
        documents = json.load(file)["certificates_and_clearances"]

    # Search through all three categories
    results = []

    if query:

        for item in contributions:
            if contains_query(item, query):
                results.append({
                    "title": item["title"],
                    "category": "Government Contributions",
                    "url": f"/gov_contributions#{contribution_ids.get(item['title'], '')}"
                })

        for item in government_ids:
            if contains_query(item, query):
                results.append({
                    "title": item["title"],
                    "category": "Government-Issued IDs",
                    "url": f"/gov_issued_ids#{government_id_anchors.get(item['title'], '')}"
                })

        for item in documents:
            if contains_query(item, query):
                results.append({
                    "title": item["title"],
                    "category": "Documents",
                    "url": f"/documents#{document_anchors.get(item['title'], '')}"
                })

    return render_template(
        "search.html",
        query=query,
        results=results
    )


if __name__ == "__main__":
    app.run(debug=True)