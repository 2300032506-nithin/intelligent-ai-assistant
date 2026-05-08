from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_ollama import OllamaLLM

DB_DIR = "vectordb"

def answer_question(query):
    # Load embedding model
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Load FAISS vector DB
    db = FAISS.load_local(
        DB_DIR,
        embeddings,
        allow_dangerous_deserialization=True
    )

    # Retrieve relevant chunks
    docs = db.similarity_search(query, k=2)

    # 🔒 ADD THIS CHECK (VERY IMPORTANT)
    if not docs:
        return (
            "❌ Sorry, I can't answer this because it is not covered in my documents.\n\n"
            "Please ask something related to Wi-Fi, printers, or system troubleshooting.",
            []
        )

    # Build context
    context = "\n\n".join([d.page_content for d in docs])

    prompt = f"""
Answer in 3–4 bullet points only.
Keep the answer under 60 words.
You are a friendly tech support chatbot 🤖.
Answer in very simple English.
Keep answers short and clear.
Use bullet points if needed.
Do NOT add extra technical details.
If the answer is not in the context, say:
"Sorry, I don't know this based on the documents."

Context:
{context}

User Question:
{query}

Answer:
"""

    # Local LLM (phi3 / qwen)
    llm = OllamaLLM(model="qwen2:1.5b")

    answer = llm.invoke(prompt)

    return answer, docs