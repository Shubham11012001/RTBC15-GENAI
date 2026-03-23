import os

def create_project_structure():
    folders = [
        "src",
        "templates",
        "static",
        "data",
        "models"
    ]

    files = [
        "app.py",
        "requirements.txt",
        "src/ingest.py",
        "src/retrieval.py",
        "templates/index.html",
        "static/style.css"
    ]

    for folder in folders:
        os.makedirs(folder, exist_ok=True)

    for file in files:
        with open(file, "w") as f:
            pass

    print("Project structure created successfully!")

if __name__ == "__main__":
    create_project_structure()