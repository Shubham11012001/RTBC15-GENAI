## Project Breakdown: Medical Chatbot

**1. Core Objective**
* **Goal:** To create an innovative AI-driven chatbot that provides insightful, context-aware medical information.
* **Method:** Combines Large Language Models (LLMs) with Vector Database technology (RAG architecture).

**2. Key Technical Stack**
* **LLM Integration:** Uses the **Llama-2-7B-Chat-GGML** model. This specific version is optimized for efficient performance on consumer-grade hardware.
* **Vector Database:** Employs **Pinecone** to store and retrieve sentence embeddings, ensuring the bot finds relevant medical facts quickly.
* **Backend Framework:** Built using **Flask** (Python) for the server-side logic.
* **Frontend:** A user-friendly web interface designed with **HTML and CSS**.

**3. Development Architecture**
* **Modular Structure:** Uses a `template.py` file to automatically generate a clean, maintainable folder structure (following software engineering best practices).
* **Knowledge Source:** The primary data is extracted from **The Gale Encyclopedia of Medicine** (provided as a PDF).

**4. Functional Workflow**
* **Data Ingestion:** The PDF is parsed, split into text chunks, and converted into mathematical "embeddings."
* **Retrieval:** When a user asks a question, the system searches Pinecone for the most relevant medical text.
* **Generation:** Llama-2 uses that specific text to generate an accurate, conversational response.

---

### The "Build-It" Prompt
Copy and paste this into an AI coding assistant to generate the starter code:

> "I am building a RAG-based Medical Chatbot. Please provide a Python implementation for the following:
> 
> 1. **Project Setup:** Create a `template.py` script to generate a folder structure including `/src`, `/templates`, `/static`, and `/data`.
> 2. **Ingestion Script:** Write a script using `LangChain` to load 'The Gale Encyclopedia of Medicine.pdf', split it into chunks, and upsert the embeddings to a **Pinecone** index using HuggingFace embeddings.
> 3. **Flask App:** Create an `app.py` that initializes the **Llama-2-7B-Chat-GGML** model (via CTransformers). It should have a route `/get` to handle chat queries.
> 4. **Chain Logic:** Implement a RetrievalQA chain that connects the Pinecone vector store with the Llama-2 model to provide context-based answers.
> 5. **UI:** Provide a basic `index.html` and `style.css` for a professional-looking chat interface."
