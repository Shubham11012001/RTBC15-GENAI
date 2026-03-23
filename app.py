from flask import Flask, render_template, request, jsonify
from src.retrieval import get_qa_chain

app = Flask(__name__)

qa_chain = get_qa_chain()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chat():
    user_input = request.json["message"]

    response = qa_chain.run(user_input)

    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)