# 📚 STDassist - Ο Έξυπνος Βοηθός σας για τις Σημειώσεις

> Μια πανίσχυρη εφαρμογή **Retrieval-Augmented Generation (RAG)** που μετατρέπει τις σημειώσες σας σε έναν διαδραστικό βοηθό!

![Python](https://img.shields.io/badge/Python-3.13+-blue?style=flat-square&logo=python)
![LangChain](https://img.shields.io/badge/LangChain-1.2.9-green?style=flat-square)
![Ollama](https://img.shields.io/badge/Ollama-Enabled-brightgreen?style=flat-square)
![FAISS](https://img.shields.io/badge/FAISS-Vector%20DB-orange?style=flat-square)

---

## 🎯 Τι είναι το STDassist;

Το **STDassist** είναι ένας ευφυής βοηθός που:

✨ **Διαβάζει τις σημειώσες σας** από PDF αρχεία  
🔍 **Κατανοεί το περιεχόμενο** χρησιμοποιώντας AI embeddings  
💡 **Απαντά ακριβή ερωτήματα** σχετικά με τις σημειώσες  
📖 **Δείχνει τις πηγές** για κάθε απάντηση  
⚡ **Τρέχει τοπικά** χωρίς internet ή subscriptions  

---

## 🚀 Γρήγορη Εκκίνηση

### 1️⃣ Προαπαιτούμενα

```bash
# Εγκατάστηση Python 3.13+
python --version

# Εγκατάστηση Ollama (για τα LLM μοντέλα)
# Windows: https://ollama.ai/download/windows
# Mac/Linux: https://ollama.ai
```

### 2️⃣ Κλωνοποίηση & Setup

```bash
# Κλωνοποίηση του repository
git clone <your-repo-url>
cd STDassist

# Δημιουργία virtual environment
python -m venv .venv

# Ενεργοποίηση (Windows)
.venv\Scripts\activate

# Εγκατάσταση dependencies
pip install -r requirements.txt

# Κατέβασμα του LLM μοντέλου
ollama pull llama3.2:1b
```

### 3️⃣ Προσθήκη των σημειώσων σας

```bash
# Τοποθέτηση του PDF σας στο φάκελο data/
cp your_notes.pdf data/notes.pdf
```

### 4️⃣ Δημιουργία της βάσης δεδομένων

```bash
# Δημιουργία vector database από τις σημειώσες
python create_database.py
```

Αναμονή... θα δείτε:
```
🔄 Φόρτωση PDF...
✅ Φορτώθηκαν 35 σελίδες.
🔄 Τεμαχισμός κειμένου...
✅ Δημιουργήθηκαν 56 chunks.
🔄 Δημιουργία Embeddings...
🚀 Η βάση δεδομένων αποθηκεύτηκε επιτυχώς!
```

### 5️⃣ Ρωτήστε ερωτήματα!

```bash
# Παράδειγμα 1
python ask.py "What is the A* algorithm?"

# Παράδειγμα 2
python ask.py "Explain heuristic search"

# Παράδειγμα 3
python ask.py "What are the main differences between DFS and BFS?"
```

---

## 📋 Δομή Έργου

```
STDassist/
├── ask.py                      # 🔍 Main script για ερωτήματα
├── create_database.py          # 🛠️ Δημιουργία vector DB
├── README.md                   # 📚 Αυτό το αρχείο
├── requirements.txt            # 📦 Python dependencies
│
├── data/
│   └── notes.pdf              # 📄 Οι σημειώσες σας
│
└── vectorstore/
    └── db_faiss/              # 🗂️ Vector database (δημιουργείται αυτόματα)
        ├── index.faiss
        └── index.pkl
```

---

## ⚙️ Πώς λειτουργεί;

```mermaid
┌─────────────────┐
│  notes.pdf      │
└────────┬────────┘
         │
    🔄 Extract Text
         │
    ▼────────────────────┐
    Break into Chunks    │
    ├─ Chunk 1          │
    ├─ Chunk 2          │ 
    └─ Chunk N          │
         │               │
    🔄 Create Embeddings│ (HuggingFace)
    convert to vectors  │
         │               │
    ▼────────────────────▼
   Storage in FAISS      
   (Vector Database)
         │
         ▼
   User Question
   "What is A*?"
         │
    🔍 Find similar chunks
    (Top 5 most relevant)
         │
    ▼─────────────────┐
    Create Prompt    │
    + Context        │
    + Question       │ 
         │            │
    🤖 LLM            │ (llama3.2:1b)
    Generate Answer  │
         │            │
    ▼─────────────────▼
   Display Answer + Sources
```

### Τα Στάδια:

1. **📄 Loading**: Διαβάζουμε το PDF
2. **✂️ Chunking**: Σπάμε το κείμενο σε κομμάτια (~1000 χαρακτήρες)
3. **🧮 Embeddings**: Μετατρέπουμε το κείμενο σε διανύσματα (vectors)
4. **💾 Storage**: Αποθηκεύουμε στη FAISS βάση δεδομένων
5. **🔍 Retrieval**: Όταν ρωτάτε, ψάχνουμε τα 5 πιο σχετικά κομμάτια
6. **🤖 Generation**: Το LLM δημιουργεί απάντηση βασισμένη στα chunks

---

## 🎮 Χρήση

### Βασικά παραδείγματα:

```bash
# Απλή ερώτηση
python ask.py "What is BFS?"

# Πολύ-μέρος ερώτηση
python ask.py "Compare and contrast depth-first search and breadth-first search algorithms"

# Τεχνικό ερώτημα
python ask.py "What is the time complexity of Dijkstra's algorithm?"

# Εξήγηση
python ask.py "Explain how A* algorithm works step by step"
```

### Output Example:

```
🔍 Ερώτηση: What is the A* algorithm?
⏳ Φόρτωση της βάσης γνώσης...
🤖 Σύνδεση με το llama3.2:1b...
🚀 Σκέφτομαι...

==================================================
🤖 ΑΠΑΝΤΗΣΗ:
The A* algorithm is a type of search algorithm that is used to find the 
shortest path between two points in a graph. It works by using a combination
of the actual cost and an estimated cost...
==================================================

📚 ΠΗΓΕΣ:
- Αλγόριθμος αναζήτησης A*
  Ιδέα: Ελαχιστοποίηση του συνολικού εκτιμώμενου κόστους...
- Πληροφορημένη (ευριστική) αναζήτηση
  Πληροφορία: Μια εκτίμηση ή μαντεψιά του πόσο κοντά στο στόχο...
```

---

## ⚡ Προχωρημένες Ρυθμίσεις

### Αλλαγή του LLM μοντέλου

Επεξεργάστε `ask.py`:

```python
# Αλλάξτε αυτήν τη γραμμή:
MODEL_NAME = "llama3.2:1b"  # Τρέχον

# Σε ένα από αυτά:
MODEL_NAME = "phi"           # Γρήγορο, καλό quality
MODEL_NAME = "tinyllama"     # Πολύ μικρό (χαμηλή ποιότητα)
MODEL_NAME = "llama3:8b"     # Μεγάλο (χρειάζεται περισσότερη RAM)
```

Κατέβασμα του νέου μοντέλου:
```bash
ollama pull phi
```

### Αλλαγή του αριθμού chunks

Επεξεργάστε `ask.py`:

```python
# Περισσότερα chunks = πιο ακριβή αναζήτηση αλλά πιο αργή
retriever = db.as_retriever(search_type="similarity", search_kwargs={"k": 5})
                                                                    # ↑ Αλλάξτε αυτό
```

### Αλλαγή του μεγέθους chunks

Επεξεργάστε `create_database.py`:

```python
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,      # Αλλάξτε σ'ένα μεγαλύτερο/μικρότερο νούμερο
    chunk_overlap=200     # Πόση επικάλυψη μεταξύ chunks
)
```

Μετά, ξανατρέξτε:
```bash
python create_database.py
```

---

## 🔧 Troubleshooting

### ❌ "Model requires more system memory"

**Πρόβλημα**: Δεν έχετε αρκετή RAM

**Λύσεις**:
```bash
# 1. Χρησιμοποιήστε ένα μικρότερο μοντέλο
ollama pull tinyllama
# Στο ask.py αλλάξτε: MODEL_NAME = "tinyllama"

# 2. Κλείστε άλλες εφαρμογές για να ελευθερώσετε RAM

# 3. Χρησιμοποιήστε GPU acceleration (αν έχετε NVIDIA)
```

### ❌ "No module named 'langchain_classic'"

**Λύση**:
```bash
pip install langchain-classic
```

### ❌ "Cannot connect to Ollama"

**Λύσεις**:
```bash
# 1. Ελέγξτε ότι το Ollama είναι ενεργό
ollama list

# 2. Ξανακτυπώστε το Ollama
ollama serve

# 3. Σε ένα άλλο terminal, τρέξτε το script
python ask.py "Your question"
```

### ❌ "FAISS index not found"

**Λύση**:
```bash
# Ξανατρέξτε τη δημιουργία της βάσης δεδομένων
python create_database.py
```

---

## 📊 Απόδοση

| Μέγεθος PDF | Χρόνος Δημιουργίας DB | Χρόνος Απάντησης | Ακρίβεια |
|---|---|---|---|
| 35 σελίδες | ~30 sec | ~2-5 sec | ⭐⭐⭐⭐⭐ |
| 100 σελίδες | ~60 sec | ~3-7 sec | ⭐⭐⭐⭐⭐ |

---

## 🎓 Τι μπορείτε να κάνετε

✅ Σημειώσεις στα Αγγλικά ή Ελληνικά  
✅ PDF αρχεία από διάφορα μαθήματα  
✅ Ερωτήσεις για material comprehension  
✅ Συγκρίσεις ανάμεσα σε έννοιες  
✅ Εξηγήσεις περισσότερο detail  

---

## 🛠️ Τεχνολογίες

- **🐍 Python 3.13** - Γλώσσα προγραμματισμού
- **🔗 LangChain** - Framework για LLM applications
- **🦙 Ollama** - Τοπικά LLM μοντέλα
- **🧠 HuggingFace Embeddings** - Semantic understanding
- **🗂️ FAISS** - Vector database
- **📄 PyPDF** - PDF processing

---

## 🚨 Σημαντικές Σημειώσεις

⚠️ **Πρώτη φορά**: Η πρώτη εκτέλεση θα χρειαστεί χρόνο για:
- Download του embedding model (~300 MB)
- Download του LLM (~1.3 GB)
- Δημιουργία της vector database

⚠️ **RAM Requirements**:
- Ελάχιστο: 4 GB
- Συνιστώμενο: 8 GB
- Βέλτιστο: 16 GB+

⚠️ **Διακοπές Internet**: Δεν χρειάζεστε internet μετά τη setup! Όλα τρέχουν τοπικά 🚀

---

## 📝 License

MIT License - Χρησιμοποιήστε ελεύθερα!

---

## 🤝 Συνεισφορές

Οι συνεισφορές είναι καλοδεχούμενες! 

```bash
# 1. Fork το project
# 2. Δημιουργήστε ένα branch (git checkout -b feature/amazing-feature)
# 3. Commit τις αλλαγές (git commit -m 'Add amazing feature')
# 4. Push στο branch (git push origin feature/amazing-feature)
# 5. Open a Pull Request
```

---

## 💡 Μελλοντικές Ιδέες

- [ ] Web UI με Streamlit/Gradio
- [ ] Υποστήριξη πολλαπλών PDF αρχείων
- [ ] Ελληνική γλώσσα support με μεγαλύτερα μοντέλα
- [ ] Αποθήκευση ιστορικού ερωτημάτων
- [ ] Export απαντήσεων σε PDF/Word
- [ ] Chat interface (conversational QA)
- [ ] Ανάλυση σημαντικών σημείων
- [ ] Δημιουργία quiz από σημειώσες

---

## 📞 Υποστήριξη

Αν αντιμετωπίσετε κάποιο πρόβλημα:

1. Ελέγξτε το [Troubleshooting](#-troubleshooting) section
2. Διαβάστε το [FAQ](#faq)
3. Ανοίξτε ένα GitHub Issue

---

## 🎉 Ευχαριστώ!

 
**Έκδοση**: 1.0.0
