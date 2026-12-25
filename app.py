import random
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


QUESTIONS = [
    {
        "question": "What is Docker primarily used for?",
        "options": [
            "Writing source code",
            "Packaging and running apps in containers",
            "Editing videos",
            "Hosting Git repositories"
        ],
        "answer": 1
    },
    {
        "question": "What is a Docker image?",
        "options": [
            "A running application",
            "A virtual machine",
            "A template used to create containers",
            "A Docker Hub account"
        ],
        "answer": 2
    },
    {
        "question": "What is a Docker container?",
        "options": [
            "An instance of a Docker image",
            "A file containing build instructions",
            "A cloud storage service",
            "A programming language"
        ],
        "answer": 0
    },
    {
        "question": "What is Docker Compose primarily used for?",
        "options": [
            "Writing Dockerfiles automatically",
            "Managing multi-container applications",
            "Uploading images to Docker Hub",
            "Monitoring Git repositories"
        ],
        "answer": 1
    },
    {
        "question": "Which file is commonly used to configure Docker Compose?",
        "options": [
            "Dockerfile",
            "requirements.txt",
            "compose.yaml",
            "package.json"
        ],
        "answer": 2
    },
    {
        "question": "Which command builds a Docker image?",
        "options": [
            "docker run",
            "docker pull",
            "docker build",
            "docker ps"
        ],
        "answer": 2
    },
    {
        "question": "Can multiple containers be created from the same Docker image?",
        "options": [
            "No, one image supports only one container",
            "Yes, multiple containers can use the same image",
            "Only with Docker Compose",
            "Only if the image is on Docker Hub"
        ],
        "answer": 1
    },
    {
        "question": "What is Docker Hub commonly used for?",
        "options": [
            "Writing application code",
            "Managing databases",
            "Storing and sharing container images",
            "Creating virtual machines"
        ],
        "answer": 2
    },
    {
        "question": "What does docker pull do?",
        "options": [
            "Downloads an image from a registry",
            "Starts a running container",
            "Builds an image from a Dockerfile",
            "Deletes unused containers"
        ],
        "answer": 0
    },
    {
        "question": "What happens when you run docker compose up?",
        "options": [
            "Deletes all Docker images",
            "Builds, creates, and starts services as needed",
            "Uploads containers to Docker Hub",
            "Creates a new Dockerfile"
        ],
        "answer": 1
    }
]

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/api/question")
def question():
    index = random.randrange(len(QUESTIONS))
    item = QUESTIONS[index]
    return jsonify({"id": index, "question": item["question"], "options": item["options"]})

@app.post("/api/check")
def check():
    payload = request.get_json(silent=True) or {}
    index = payload.get("id")
    selected = payload.get("selected")
    if type(index) is not int or not 0 <= index < len(QUESTIONS):
        return jsonify({"error": "Invalid question"}), 400
    if type(selected) is not int or not 0 <= selected < len(QUESTIONS[index]["options"]):
        return jsonify({"error": "Invalid answer"}), 400
    correct = QUESTIONS[index]["answer"]
    return jsonify({"correct": selected == correct, "correct_answer": correct})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
