# 🏥 AI Medical Chatbot (RAG-Based)

An AI-powered Medical Chatbot built using **Retrieval-Augmented Generation (RAG)** that provides context-aware, reliable responses by combining a **local LLM** with a **vector database**.

---

## 🚀 Overview

This project demonstrates how to build a **production-style GenAI application** using:

* 📄 Domain-specific knowledge (medical PDF)
* 🧠 Local Large Language Model (LLaMA2)
* 🔍 Semantic search via vector database (Pinecone)
* 🔗 LangChain for orchestration

Unlike generic chatbots, this system retrieves **relevant medical context** before generating responses, reducing hallucinations.

---

## 🧠 Architecture

```text
User Query
   ↓
Embedding (HuggingFace)
   ↓
Pinecone Vector Search
   ↓
Top-K Relevant Chunks
   ↓
LLaMA2 (via CTransformers)
   ↓
Generated Response
```

---

## 🛠️ Tech Stack

| Layer         | Technology                     |
| ------------- | ------------------------------ |
| Backend       | Flask (Python)                 |
| LLM           | LLaMA-2-7B-Chat (GGML, local)  |
| Embeddings    | sentence-transformers (MiniLM) |
| Vector DB     | Pinecone (Serverless)          |
| Orchestration | LangChain                      |
| Frontend      | HTML, CSS                      |
| Data Source   | Medical PDF                    |

---

## 📂 Project Structure

```
medical-chatbot/
│
├── src/
│   ├── ingest.py          # PDF → embeddings → Pinecone
│   ├── retrieval.py       # RAG pipeline
│
├── templates/
│   └── index.html         # Chat UI
│
├── static/
│   └── style.css
│
├── data/
│   └── medical.pdf        # Knowledge base
│
├── models/
│   └── llama-2.ggml.bin   # Local LLM
│
├── app.py                 # Flask server
├── template.py            # Project scaffolding
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone <your-repo-url>
cd medical-chatbot
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate     # Mac/Linux
venv\Scripts\activate        # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
pip install langchain-pinecone
```

---

### 4️⃣ Setup Environment Variables

Create a `.env` file:

```env
PINECONE_API_KEY=your_api_key
PINECONE_ENV=your_environment
```

---

### 5️⃣ Add Data

Place your PDF inside:

```
/data/your-medical-pdf.pdf
```

---

### 6️⃣ Download Model

Download LLaMA2 GGML model and place it in:

```
/models/
```

---

### 7️⃣ Run Data Ingestion

```bash
python src/ingest.py
```

This step:

* Loads PDF
* Splits text
* Creates embeddings
* Stores them in Pinecone

---

### 8️⃣ Run Application

```bash
python app.py
```

Open in browser:

```
http://127.0.0.1:5000
```

---

## 💬 Example Queries

* What is diabetes?
* Symptoms of hypertension
* Treatment for asthma

---

## ⚠️ Challenges & Fixes

### 🔴 Pinecone SDK Changes

* Migrated from `pinecone.init()` → `Pinecone()` client
* Added `ServerlessSpec` for index creation

---

### 🔴 LangChain Compatibility

* Switched to `langchain-pinecone` for v3 support

---

### 🔴 Token Limit Errors

* Reduced chunk size (300)
* Limited retrieval (`k=2`)
* Reduced output tokens

---

### 🔴 Python Compatibility

* Used Python 3.10 (avoids Pydantic issues)

---

## ⚖️ Trade-offs

| Choice          | Trade-off                            |
| --------------- | ------------------------------------ |
| Local LLM       | + Privacy, - Slower                  |
| Small chunks    | + Avoid overflow, - Less context     |
| Top-K = 2       | + Fast, - May miss info              |
| Quantized model | + Low memory, - Slight accuracy loss |

---

## 🔐 Limitations

* Not a substitute for professional medical advice
* Limited context window
* No conversation memory
* Dependent on PDF quality

---

## 🔮 Future Improvements

* Add conversation memory
* Streaming responses (real-time typing)
* Upgrade to Mistral/Mixtral
* Authentication & user sessions
* Voice-based interaction
* Multi-document support

-----------------

# ⚙️ Setup & Run Instructions

Follow the steps below to set up and run the Medical Chatbot locally.

---

## 🧩 Prerequisites

Ensure the following are installed:

* Python **3.9 – 3.11** (Recommended: 3.10)
* pip (Python package manager)
* Git (optional)
* Minimum **8 GB RAM** (for local LLM)

---

## 📥 1. Clone the Repository

```bash
git clone <your-repo-url>
cd medical-chatbot
```

---

## 🐍 2. Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

**Mac/Linux:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

---

## 📦 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
pip install langchain-pinecone
```

---

## 🔐 4. Configure Environment Variables

Create a `.env` file in the root directory:

```env
PINECONE_API_KEY=your_api_key
PINECONE_ENV=your_environment
```

---

## 📄 5. Add Dataset

Place your medical PDF inside the `data` folder:

```bash
/data/The Gale Encyclopedia of Medicine.pdf
```

---

## 🤖 6. Add LLM Model

Download the quantized LLaMA2 model and place it in:

```bash
/models/llama-2-7b-chat.ggmlv3.q2_K.bin
```

---

## 📥 7. Run Data Ingestion

```bash
python src/ingest.py
```

### 🔍 What this does:

* Loads PDF
* Splits into chunks
* Generates embeddings
* Stores vectors in Pinecone

> ⏱️ This may take a few minutes depending on dataset size.

---

## 🚀 8. Run the Application

```bash
python app.py
```

---

## 🌐 9. Open in Browser

```
http://127.0.0.1:5000
```

---

## 💬 10. Test the Chatbot

Try sample queries:

* What is diabetes?
* Symptoms of hypertension
* Treatment for asthma

---

## 🛑 11. Stop the Server

Press:

```bash
Ctrl + C
```

## 🔁 Execution Flow

```text
Run ingest.py → Store embeddings in Pinecone  
Run app.py → Start Flask server  
Open browser → Interact with chatbot  
```

