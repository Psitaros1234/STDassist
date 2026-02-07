import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# 1. Ορισμός μονοπατιών (Software Engineering best practice: μην βάζεις hardcoded paths παντού)
PDF_PATH = "data/notes.pdf"  # Βεβαιώσου ότι το αρχείο υπάρχει εδώ!
DB_PATH = "vectorstore/db_faiss"

def create_vector_db():
    # --- Βήμα Α: Φόρτωση ---
    if not os.path.exists(PDF_PATH):
        print(f"❌ Σφάλμα: Το αρχείο {PDF_PATH} δεν βρέθηκε.")
        return

    print("🔄 Φόρτωση PDF...")
    loader = PyPDFLoader(PDF_PATH)
    documents = loader.load()
    print(f"✅ Φορτώθηκαν {len(documents)} σελίδες.")

    # --- Βήμα Β: Τεμαχισμός (Chunking) ---
    print("🔄 Τεμαχισμός κειμένου...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,  # Μεγαλύτερα chunks για περισσότερο context
        chunk_overlap=200  # Περισσότερη επικάλυψη για συνέχεια
    )
    texts = text_splitter.split_documents(documents)
    print(f"✅ Δημιουργήθηκαν {len(texts)} chunks.")

    # --- Βήμα Γ: Embeddings (Κείμενο -> Διανύσματα) ---
    # Εδώ χρησιμοποιούμε ένα δωρεάν μοντέλο από το HuggingFace που τρέχει τοπικά (CPU)
    print("🔄 Δημιουργία Embeddings (αυτό μπορεί να πάρει λίγο χρόνο)...")
   # Χρησιμοποιούμε μοντέλο που υποστηρίζει Ελληνικά
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
    # --- Βήμα Δ: Αποθήκευση σε Vector DB (FAISS) ---
    print("🔄 Αποθήκευση στη βάση δεδομένων...")
    db = FAISS.from_documents(texts, embeddings)
    db.save_local(DB_PATH)
    
    print(f"🚀 Η βάση δεδομένων αποθηκεύτηκε επιτυχώς στο '{DB_PATH}'!")

if __name__ == "__main__":
    create_vector_db()