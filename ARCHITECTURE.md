# 📖 Architecture & Documentation

## System Architecture

```
STDassist System Overview
═══════════════════════════════════════════════════════════

INPUT LAYER
───────────────────────────────────────────────────────────
    PDF File (notes.pdf)
           ↓
    
PROCESSING LAYER
───────────────────────────────────────────────────────────
    1. PyPDFLoader → Extract text from PDF
    2. RecursiveCharacterTextSplitter → Break into chunks
       └─ Chunk size: 1000 characters
       └─ Overlap: 200 characters
    3. HuggingFaceEmbeddings → Convert to vectors
       └─ Model: sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
       └─ Creates high-dimensional vector representation
    
STORAGE LAYER
───────────────────────────────────────────────────────────
    FAISS Vector Database
    └─ Stores all embeddings
    └─ Enables similarity search
    
RETRIEVAL LAYER
───────────────────────────────────────────────────────────
    User Query
       ↓
    Embed Query → Find similar chunks
       ↓
    Return top 5 most relevant chunks
    
GENERATION LAYER
───────────────────────────────────────────────────────────
    LangChain RAG Chain
    ├─ Input: User question + Retrieved context
    ├─ LLM: llama3.2:1b (via Ollama)
    └─ Output: Natural language answer + sources
    
OUTPUT LAYER
───────────────────────────────────────────────────────────
    Formatted Answer
    ├─ Main answer
    ├─ Source documents
    └─ Source chunks
```

## Component Details

### 1. Document Loader (PyPDFLoader)
- **Purpose**: Extract text from PDF files
- **Input**: `data/notes.pdf`
- **Output**: List of Document objects with page content and metadata

### 2. Text Splitter (RecursiveCharacterTextSplitter)
- **Purpose**: Break long documents into manageable chunks
- **Parameters**:
  - `chunk_size=1000`: Maximum characters per chunk
  - `chunk_overlap=200`: Overlap between chunks for continuity
- **Why**: Small chunks = precise retrieval, but might miss context
  - Large chunks = more context, but slower search

### 3. Embeddings (HuggingFaceEmbeddings)
- **Purpose**: Convert text to dense vectors
- **Model**: `paraphrase-multilingual-MiniLM-L12-v2`
- **Dimensions**: 384-dimensional vectors
- **Why**: Semantic similarity search
  - "What is A*?" and "Describe the A* algorithm" → similar vectors

### 4. Vector Store (FAISS)
- **Purpose**: Efficient similarity search
- **Index Type**: Flat (exact search)
- **Speed**: O(n) search, but low latency for < 10K vectors
- **Alternative**: Could use HNSW for larger datasets

### 5. Retriever
- **Type**: Similarity-based search
- **k=5**: Return top 5 most relevant chunks
- **Search algorithm**: L2 distance (Euclidean)

### 6. Language Model (llama3.2:1b)
- **Framework**: Ollama (local inference)
- **Model**: Llama 3.2 1 Billion parameters
- **Context**: 8K tokens
- **Speed**: ~2-5 seconds per query on CPU
- **RAM**: ~1.3GB

### 7. RAG Chain (RetrievalQA)
- **Chain type**: "stuff" (concatenate all retrieved documents)
- **Prompt template**: Guides the LLM behavior
- **Output**: Direct answer + source documents

## Data Flow Example

```
Query: "What is the A* algorithm?"
    ↓
Embedding Model:
    Input:  "What is the A* algorithm?"
    Output: [0.23, -0.15, 0.87, ..., -0.04]  (384 dimensions)
    ↓
FAISS Search:
    Find chunks with similarity > threshold
    ↓ (Returns top 5)
    ├─ Chunk 1: "A* algorithm combines BFS with heuristics..."
    ├─ Chunk 2: "Cost function: f(n) = g(n) + h(n)"
    ├─ Chunk 3: "where g(n) is actual cost..."
    ├─ Chunk 4: "and h(n) is estimated cost"
    └─ Chunk 5: "A* is admissible if h(n) never overestimates"
    ↓
RAG Chain:
    Combine chunks + prompt + question
    ↓
LLM (llama3.2:1b):
    "The A* algorithm is a graph search algorithm that combines
     the benefits of Dijkstra's algorithm and greedy best-first search.
     It uses a cost function f(n) = g(n) + h(n) where..."
    ↓
Output:
    Answer + Source documents
```

## Performance Metrics

### Indexed 35-page PDF:

| Metric | Value | Notes |
|--------|-------|-------|
| Total chunks | 56 | Size: 1000 chars, overlap: 200 |
| Embedding vector size | 384 | Multilingual model |
| Indexing time | ~30 sec | One-time cost |
| Query embedding time | ~50ms | Fast |
| Similarity search time | ~10ms | FAISS is very fast |
| LLM inference time | ~2-5 sec | Depends on answer length |
| **Total query time** | **~3-6 sec** | Dominated by LLM |

## Alternatives & Trade-offs

### Alternative Embedding Models
```python
# Current (balanced)
"sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
└─ Size: 76MB, Speed: ⭐⭐⭐⭐⭐, Quality: ⭐⭐⭐⭐

# Better quality (slower)
"sentence-transformers/all-mpnet-base-mean-tokens"
└─ Size: 430MB, Speed: ⭐⭐⭐, Quality: ⭐⭐⭐⭐⭐

# Faster (lower quality)
"sentence-transformers/all-MiniLM-L6-v2"
└─ Size: 22MB, Speed: ⭐⭐⭐⭐⭐, Quality: ⭐⭐⭐
```

### Alternative Vector Stores
```python
# Current (simple, fast for small data)
FAISS
└─ Best for: < 100K vectors, exact search

# Better for large scale
Pinecone
└─ Best for: Cloud, large scale, managed

Weaviate
└─ Best for: Hybrid search, flexible schema

Milvus
└─ Best for: Large scale, self-hosted
```

### Alternative LLM Models
```python
# Current (balanced: speed + quality)
llama3.2:1b
└─ Size: 1.3GB, Speed: ⭐⭐⭐⭐, Quality: ⭐⭐⭐

# Better quality
llama3:8b
└─ Size: 4.7GB, Speed: ⭐⭐⭐, Quality: ⭐⭐⭐⭐⭐

# Very fast
phi
└─ Size: 1.6GB, Speed: ⭐⭐⭐⭐⭐, Quality: ⭐⭐⭐⭐

# Smallest
tinyllama
└─ Size: 637MB, Speed: ⭐⭐⭐⭐⭐, Quality: ⭐⭐
```

## Future Improvements

### Tier 1 (Easy)
- [ ] Add multi-language support with language detection
- [ ] Implement question history/caching
- [ ] Add feedback mechanism for answers

### Tier 2 (Medium)
- [ ] Web UI with Streamlit
- [ ] Support for multiple PDF files
- [ ] Conversation memory (chat history)

### Tier 3 (Advanced)
- [ ] Hybrid retrieval (dense + sparse)
- [ ] Re-ranking with cross-encoders
- [ ] Fine-tuned embedding model on domain-specific data
- [ ] GPU acceleration

## Development Notes

### Testing the System

```bash
# Test with different questions
python ask.py "What is BFS?"
python ask.py "Explain the time complexity of Dijkstra's algorithm"
python ask.py "Compare DFS and BFS"

# Monitor performance
# Check: How long does each step take?
# Check: Are the retrieved chunks relevant?
# Check: Is the answer correct?
```

### Debugging

1. **Check retrieved chunks**:
   ```python
   # In ask.py, print docs before LLM
   for doc in result['source_documents']:
       print(f"Score: {doc.metadata}")
       print(f"Content: {doc.page_content[:200]}")
   ```

2. **Check embeddings**:
   ```python
   # Test if semantic search works
   query_embedding = embeddings.embed_query("test")
   print(f"Embedding dimensions: {len(query_embedding)}")
   ```

3. **Check LLM connection**:
   ```bash
   ollama list  # Check if model is loaded
   ollama pull llama3.2:1b  # Re-download if needed
   ```

---

**Last Updated**: February 2026
