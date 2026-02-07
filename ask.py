import sys
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import RetrievalQA

# Ρυθμίσεις (Πρέπει να ταιριάζουν με το create_database.py)
DB_PATH = "vectorstore/db_faiss"
MODEL_NAME = "llama3.2:1b"  # Καλύτερη ποιότητα απαντήσεων

def main():
    # 1. Έλεγχος αν δόθηκε ερώτηση
    if len(sys.argv) < 2:
        print("❌ Χρήση: python ask.py \"Η ερώτησή σου εδώ\"")
        return
    
    query = sys.argv[1] # Παίρνουμε την ερώτηση από τη γραμμή εντολών
    print(f"🔍 Ερώτηση: {query}")

    # 2. Φόρτωση Embeddings και Βάσης Δεδομένων
    print("⏳ Φόρτωση της βάσης γνώσης...")
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
    
    # ΠΡΟΣΟΧΗ: Το allow_dangerous_deserialization=True χρειάζεται για να φορτώσει τοπικά αρχεία pickle.
    # Σε production περιβάλλον θα θέλαμε περισσότερη ασφάλεια, αλλά για local project είναι οκ.
    db = FAISS.load_local(DB_PATH, embeddings, allow_dangerous_deserialization=True)

    # 3. Ρύθμιση του LLM (Ollama)
    print(f"🤖 Σύνδεση με το {MODEL_NAME}...")
    llm = OllamaLLM(model=MODEL_NAME)

    # 4. Δημιουργία του Retriever (Ο μηχανισμός που ψάχνει)
    # search_kwargs={"k": 5}: Φέρε μου τα 5 πιο σχετικά κομμάτια κειμένου
    retriever = db.as_retriever(search_type="similarity", search_kwargs={"k": 5})

    # 5. Δημιουργία Prompt Template (Οδηγίες προς το μοντέλο)
    template = """
    You are a helpful assistant for Computer Science students.
    Use ONLY the information from the Context below to answer the question.
    Answer clearly and concisely in English.
    If the Context doesn't contain relevant information, say "No information found in the notes".
    Do not make up information that is not in the Context.

    Context: {context}

    Question: {question}

    Answer in English:
    """
    PROMPT = PromptTemplate(
        template=template, input_variables=["context", "question"]
    )

    # 6. Δημιουργία της αλυσίδας RAG (RetrievalQA Chain)
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff", # "Stuff" σημαίνει "πάρε όλα τα κείμενα και βάλτα στο prompt"
        retriever=retriever,
        return_source_documents=True, # Θέλουμε να ξέρουμε από πού πήρε την πληροφορία
        chain_type_kwargs={"prompt": PROMPT}
    )

    # 7. Εκτέλεση!
    print("🚀 Σκέφτομαι...")
    result = qa_chain.invoke({"query": query})

    print("\n" + "="*50)
    print("🤖 ΑΠΑΝΤΗΣΗ:")
    print(result['result'])
    print("="*50)

    # Προαιρετικό: Εμφάνιση πηγών
    print("\n📚 ΠΗΓΕΣ:")
    for doc in result['source_documents']:
        print(f"- {doc.page_content[:100]}...") # Τυπώνει τους πρώτους 100 χαρακτήρες κάθε πηγής

if __name__ == "__main__":
    main()