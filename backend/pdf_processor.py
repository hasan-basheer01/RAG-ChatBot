import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

# Load environment variables
load_dotenv()

PDF_PATH = "data/Agriculture.pdf"
VECTORSTORE_DIR = "vectorstore"

def process_pdf_and_create_vectorstore():
    if not os.path.exists(PDF_PATH):
        raise FileNotFoundError(f"PDF file not found at path: {PDF_PATH}")

    print("📄 Loading PDF document...")
    loader = PyPDFLoader(PDF_PATH)
    documents = loader.load()
    print(f"✅ Loaded {len(documents)} pages.")

    # Optimized text splitter for tabular/scheme structured documents
    print("✂️ Chunking text...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150,
        separators=["\n\n", "\n", "Welfare Scheme", "Eligibility", "Officer to be Contacted", " "]
    )
    chunks = text_splitter.split_documents(documents)
    print(f"✅ Generated {len(chunks)} document chunks.")

    # Generate Embeddings & Save Index
    print("🧠 Creating OpenAI Embeddings & Building FAISS Vector Index...")
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    
    vectorstore = FAISS.from_documents(chunks, embeddings)
    vectorstore.save_local(VECTORSTORE_DIR)
    
    print(f"🎉 Vectorstore successfully saved to './{VECTORSTORE_DIR}'!")

if __name__ == "__main__":
    process_pdf_and_create_vectorstore()