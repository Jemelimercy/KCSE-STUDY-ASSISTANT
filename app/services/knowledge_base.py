import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter 
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import Chroma

class KnowledgeBase:
    def __init__(self):
        # Using the local Ollama model you pulled (mxbai-embed-large)
        # This removes the need for Google API keys for the 'brain' storage
        self.embeddings = OllamaEmbeddings(model="mxbai-embed-large")
        self.persist_directory = "./chroma_db"
        
        # CRITICAL FIX: Reduced chunk_size to 500 to prevent the 
        # "input length exceeds context length" error you encountered.
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500, 
            chunk_overlap=50
        )

    def ingest_notes(self, folder_path: str, subject: str):
        """Processes KLB PDFs and saves them to the local vector database."""
        if not os.path.exists(folder_path):
            print(f"⚠️ Folder not found: {folder_path}")
            return

        documents = []
        # Loop through your KLB PDF files
        for file in os.listdir(folder_path):
            if file.endswith(".pdf"):
                print(f"📖 Processing: {file}...")
                try:
                    loader = PyPDFLoader(os.path.join(folder_path, file))
                    documents.extend(loader.load())
                except Exception as e:
                    print(f"❌ Error reading {file}: {e}")

        if not documents:
            print(f"⚠️ No PDFs found in {folder_path}.")
            return

        # Splitting the textbooks into smaller pieces for the AI
        chunks = self.text_splitter.split_documents(documents)
        
        # Storing the pieces in ChromaDB on your hard drive
        print(f"🧠 Embedding {len(chunks)} chunks... please wait.")
        vector_db = Chroma.from_documents(
            documents=chunks,
            embedding=self.embeddings,
            persist_directory=self.persist_directory,
            collection_name=f"{subject}_notes"
        )
        print(f"✅ Success! {subject.capitalize()} content is now in the AI brain.")

    def search_notes(self, query: str, subject: str):
        """Searches the local KLB notes for answers to student questions."""
        vector_db = Chroma(
            persist_directory=self.persist_directory,
            embedding_function=self.embeddings,
            collection_name=f"{subject}_notes"
        )
        # Retrieves the 3 most relevant sections from your KLB books
        results = vector_db.similarity_search(query, k=3)
        return " ".join([doc.page_content for doc in results])