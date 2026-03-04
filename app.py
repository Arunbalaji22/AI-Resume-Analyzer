from flask import Flask, render_template, request
import os
import PyPDF2

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Skill list
skills_list = [
    "python", "java", "c++", "html", "css", "javascript",
    "react", "node", "sql", "mongodb", "machine learning", "aws"
]

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    file = request.files["resume"]

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)

    file.save(filepath)

    text = ""

    with open(filepath, "rb") as f:
        reader = PyPDF2.PdfReader(f)

        for page in reader.pages:
            text += page.extract_text()

    text = text.lower()

    found_skills = []
    missing_skills = []

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)
        else:
            missing_skills.append(skill)

    score = int((len(found_skills) / len(skills_list)) * 100)

    return render_template(
    "result.html",
    found_skills=found_skills,
    missing_skills=missing_skills,
    score=score
)


if __name__ == "__main__":
    app.run(debug=True)