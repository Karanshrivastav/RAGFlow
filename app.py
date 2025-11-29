import os
from src.data_loader import load_all_documents
from src.vectorstore import FaissVectorStore
from src.search import RAGSearch

# Example usage
if __name__ == "__main__":
    
    docs = load_all_documents("data")
    store = FaissVectorStore("faiss_store")
    
    # Check if index exists, if not build it
    faiss_path = os.path.join("faiss_store", "faiss.index")
    meta_path = os.path.join("faiss_store", "metadata.pkl")
    if not (os.path.exists(faiss_path) and os.path.exists(meta_path)):
        print("[INFO] Building FAISS index from documents...")
        store.build_from_documents(docs)
    else:
        print("[INFO] Loading existing FAISS index...")
        store.load()
    
    #print(store.query("What is Image Segmentation?", top_k=3))
    rag_search = RAGSearch()
    query = "What is Image Segmentation?"
    summary = rag_search.search_and_summarize(query, top_k=3)
    print("Summary:", summary)