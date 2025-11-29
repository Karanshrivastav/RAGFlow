# RAGFlow - RAG Pipeline Project

A comprehensive Retrieval-Augmented Generation (RAG) pipeline built with LangChain, FAISS, and Groq LLM. This project enables efficient document ingestion, embedding generation, vector storage, and intelligent question-answering over your document collection.

## 🚀 Features

- **Multi-format Document Support**: Load documents from PDF, TXT, CSV, Excel, Word, and JSON files
- **Intelligent Chunking**: Recursive character text splitting with configurable chunk size and overlap
- **Efficient Embeddings**: Uses SentenceTransformers (default: `all-MiniLM-L6-v2`) for high-quality embeddings
- **Vector Database**: FAISS-based vector store for fast similarity search
- **RAG Pipeline**: Complete RAG implementation with context retrieval and LLM-based summarization
- **Fast LLM Integration**: Powered by Groq's `llama-3.1-8b-instant` for rapid inference

## 📁 Project Structure

```
rag_project/
├── src/
│   ├── data_loader.py      # Document loading from various formats
│   ├── embedding.py         # Embedding generation pipeline
│   ├── vectorstore.py       # FAISS vector store implementation
│   └── search.py            # RAG search and summarization
├── notebook/
│   ├── pdf_loader.ipynb     # Jupyter notebook for experimentation
│   └── document.ipynb       # Additional notebook examples
├── data/
│   ├── pdf_files/           # PDF documents
│   ├── text_files/          # Text documents
│   └── vector_store/        # ChromaDB vector store (from notebook)
├── faiss_store/             # FAISS index storage
├── app.py                   # Main application entry point
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🛠️ Installation

### Prerequisites

- Python 3.8 or higher
- pip or uv package manager

### Setup

1. **Clone the repository** (or navigate to the project directory):
   ```bash
   cd rag_project
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv .venv
   
   # On Windows
   .venv\Scripts\activate
   
   # On Linux/Mac
   source .venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   ```bash
   # Copy the example file and add your API key
   cp .env.example .env
   # Or on Windows:
   copy .env.example .env
   ```
   
   Then edit `.env` and add your Groq API key:
   ```env
   GROQ_API_KEY=your_actual_api_key_here
   ```
   
   You can get your Groq API key from [https://console.groq.com](https://console.groq.com)
   
   ⚠️ **Important**: Never commit your `.env` file to version control! It contains sensitive API keys.

## 📖 Usage

### Basic Usage

Run the main application:

```bash
python app.py
```

This will:
1. Load all documents from the `data/` directory
2. Check if a FAISS index exists; if not, build one from your documents
3. Initialize the RAG search pipeline
4. Perform a sample query and display the result

### Programmatic Usage

#### 1. Load Documents

```python
from src.data_loader import load_all_documents

# Load all supported documents from a directory
documents = load_all_documents("data")
print(f"Loaded {len(documents)} documents")
```

#### 2. Build Vector Store

```python
from src.vectorstore import FaissVectorStore

# Initialize vector store
store = FaissVectorStore("faiss_store")

# Build index from documents
store.build_from_documents(documents)

# Or load existing index
store.load()
```

#### 3. Query Documents

```python
# Simple vector search
results = store.query("What is Image Segmentation?", top_k=5)
for result in results:
    print(f"Distance: {result['distance']}")
    print(f"Text: {result['metadata']['text'][:200]}...")
```

#### 4. RAG Search with LLM

```python
from src.search import RAGSearch

# Initialize RAG search (auto-loads/builds vector store)
rag_search = RAGSearch()

# Search and get LLM-generated summary
query = "What is Image Segmentation?"
summary = rag_search.search_and_summarize(query, top_k=3)
print(f"Answer: {summary}")
```

### Customization

#### Change Embedding Model

```python
# In FaissVectorStore initialization
store = FaissVectorStore(
    persist_dir="faiss_store",
    embedding_model="all-mpnet-base-v2"  # Larger, more accurate model
)
```

#### Adjust Chunking Parameters

```python
# In EmbeddingPipeline or FaissVectorStore
store = FaissVectorStore(
    chunk_size=1500,      # Larger chunks
    chunk_overlap=300     # More overlap for context preservation
)
```

#### Use Different LLM Model

```python
# In RAGSearch initialization
rag_search = RAGSearch(
    llm_model="llama-3.1-70b-versatile"  # Larger, more capable model
)
```

## 🔧 Components

### Data Loader (`src/data_loader.py`)

Supports loading documents from:
- **PDF**: Uses PyPDFLoader
- **TXT**: Uses TextLoader with UTF-8 encoding
- **CSV**: Uses CSVLoader
- **Excel**: Uses UnstructuredExcelLoader
- **Word**: Uses Docx2txtLoader
- **JSON**: Uses JSONLoader

### Embedding Pipeline (`src/embedding.py`)

- **Document Chunking**: Recursive character text splitting
- **Embedding Generation**: SentenceTransformer-based embeddings
- Configurable chunk size and overlap for optimal retrieval

### Vector Store (`src/vectorstore.py`)

- **FAISS Integration**: Fast similarity search using L2 distance
- **Persistence**: Saves index and metadata for later use
- **Automatic Management**: Handles index creation and loading

### RAG Search (`src/search.py`)

- **Vector Retrieval**: Finds most relevant document chunks
- **Context Aggregation**: Combines top-k results
- **LLM Summarization**: Uses Groq LLM to generate answers

## 🔑 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GROQ_API_KEY` | Your Groq API key for LLM access | Yes |

### Default Settings

- **Embedding Model**: `all-MiniLM-L6-v2` (384 dimensions)
- **Chunk Size**: 1000 characters
- **Chunk Overlap**: 200 characters
- **LLM Model**: `llama-3.1-8b-instant`
- **LLM Temperature**: 0.1
- **Max Tokens**: 1024
- **Top K Retrieval**: 5 (configurable)

## 📚 Dependencies

- **langchain**: Core LangChain functionality
- **langchain-community**: Community integrations (document loaders)
- **langchain-text-splitters**: Text splitting utilities
- **langchain-groq**: Groq LLM integration
- **sentence-transformers**: Embedding generation
- **faiss-cpu**: Vector similarity search
- **chromadb**: Alternative vector database (used in notebook)
- **pypdf / pymupdf**: PDF processing
- **python-dotenv**: Environment variable management

## 🔬 Notebook Examples

Explore the Jupyter notebooks in the `notebook/` directory for:
- Interactive document loading and processing
- Vector store experimentation with ChromaDB
- RAG pipeline development and testing

```bash
jupyter notebook notebook/pdf_loader.ipynb
```

## 🐛 Troubleshooting

### Issue: "GROQ_API_KEY environment variable is not set"
**Solution**: Create a `.env` file in the project root with your API key.

### Issue: "No such file or directory: faiss.index"
**Solution**: The index needs to be built first. The app will automatically build it if it doesn't exist, or you can manually build it using:
```python
store.build_from_documents(documents)
```

### Issue: Text file loading fails
**Solution**: The loader now uses UTF-8 encoding by default. If issues persist, check file encoding.

### Issue: Model deprecation errors
**Solution**: The project uses `llama-3.1-8b-instant` by default. If you encounter deprecation warnings, check [Groq's documentation](https://console.groq.com/docs/deprecations) for current model recommendations.

## 📝 License

This project is open source and available for educational and commercial use.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## 📧 Support

For issues, questions, or suggestions, please open an issue on the repository.

---

**Built with ❤️ using LangChain, FAISS, and Groq**

