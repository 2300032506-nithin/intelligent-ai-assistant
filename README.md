# Intelligent AI Assistant 

An AI-powered intelligent assistant built using **Python**, **Streamlit**, and **RAG (Retrieval-Augmented Generation)** architecture.  
This project allows users to interact with an AI chatbot capable of retrieving relevant information from documents using vector databases and embeddings.

---

#  Features

- 🤖 AI Chat Assistant
- 📄 PDF/document-based question answering
- 🔍 Retrieval-Augmented Generation (RAG)
- 🧠 Vector Database Integration
- 🌐 Interactive Streamlit UI
- ⚡ Fast and responsive interface
- 📚 Context-aware responses

---

# 🛠️ Tech Stack

- Python
- Streamlit
- LangChain 
- Vector Database
- OLLAMA
- FAISS

---

# 📂 Project Structure

intelligent-ai-assistant/
│
├── data/
│
├── README.md
│
├── src/
│   ├── vectordb/
│   ├── app.py
│   ├── ingest.py
│   ├── rag.py
│   ├── test_rag.py
│   └── ui_streamlit.py
│
├── project_developers.pdf
│
└── requirements.txt


---

#  Installation & Setup

##  Clone the Repository

``
git clone https://github.com/2300032506-nithin/intelligent-ai-assistant.git
```

## Navigate to the Project Folder

``
cd intelligent-ai-assistant
```

##  Install Dependencies

pip install -r requirements.txt
`
## 4️ Run the Streamlit Application


streamlit run src/app.py

---

# How It Works

1. Documents are ingested using `ingest.py`
2. Embeddings are generated and stored in the vector database
3. User queries are processed through the RAG pipeline
4. Relevant context is retrieved from the vector database
5. AI generates intelligent responses using retrieved information

---

#  Screenshots



#  Future Enhancements

-  Voice Assistant Integration
-  Multi-language Support
-  User Authentication
-  Chat History Storage
-  Cloud Deployment
-  Mobile Responsive UI

---

#  Developer

**Nithin Kommireddy**

GitHub: https://github.com/2300032506-nithin

---

#  Support

If you found this project useful, please give it a ⭐ on GitHub!

---
