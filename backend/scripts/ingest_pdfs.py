"""
PDF Ingestion Script for Agriculture Knowledge Base

This script reads PDF files from the documents/ folder, extracts text,
chunks it appropriately, and stores it in ChromaDB with embeddings.

Usage:
    python scripts/ingest_pdfs.py
"""

import os
import sys
from pathlib import Path
from PyPDF2 import PdfReader

# Add parent directory to path to import app modules
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.config import settings
from app.rag.chroma_db import chroma_manager

def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extract text from a PDF file
    
    Args:
        pdf_path: Path to PDF file
        
    Returns:
        Extracted text as string
    """
    try:
        reader = PdfReader(pdf_path)
        text = ""
        
        for page in reader.pages:
            text += page.extract_text() + "\n"
        
        return text.strip()
    except Exception as e:
        print(f"Error reading PDF {pdf_path}: {e}")
        return ""

def chunk_text(text: str, chunk_size: int = None, overlap: int = None) -> list:
    """
    Split text into overlapping chunks
    
    Args:
        text: Input text to chunk
        chunk_size: Size of each chunk in characters
        overlap: Number of overlapping characters between chunks
        
    Returns:
        List of text chunks
    """
    if chunk_size is None:
        chunk_size = settings.chunk_size
    if overlap is None:
        overlap = settings.chunk_overlap
    
    chunks = []
    start = 0
    
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        
        if chunk.strip():  # Only add non-empty chunks
            chunks.append(chunk.strip())
        
        start += chunk_size - overlap
    
    return chunks

def ingest_pdfs(documents_dir: str = "./documents"):
    """
    Ingest all PDF files from documents directory
    
    Args:
        documents_dir: Path to directory containing PDF files
    """
    documents_path = Path(documents_dir)
    
    if not documents_path.exists():
        print(f"❌ Documents directory not found: {documents_dir}")
        print(f"   Creating directory...")
        documents_path.mkdir(parents=True, exist_ok=True)
        print(f"   Please add PDF files to: {documents_path.absolute()}")
        return
    
    # Find all PDF files
    pdf_files = list(documents_path.glob("*.pdf"))
    
    if not pdf_files:
        print(f"❌ No PDF files found in: {documents_dir}")
        print(f"   Please add PDF files to: {documents_path.absolute()}")
        return
    
    print(f"Found {len(pdf_files)} PDF file(s)")
    print("=" * 50)
    
    all_chunks = []
    all_metadatas = []
    all_ids = []
    
    for pdf_file in pdf_files:
        print(f"\n📄 Processing: {pdf_file.name}")
        
        # Extract text
        text = extract_text_from_pdf(str(pdf_file))
        
        if not text:
            print(f"   ⚠️  No text extracted, skipping...")
            continue
        
        print(f"   Extracted {len(text)} characters")
        
        # Chunk text
        chunks = chunk_text(text)
        print(f"   Created {len(chunks)} chunks")
        
        # Create metadata and IDs for each chunk
        for i, chunk in enumerate(chunks):
            all_chunks.append(chunk)
            all_metadatas.append({
                "source": pdf_file.name,
                "chunk_index": i,
                "total_chunks": len(chunks)
            })
            all_ids.append(f"{pdf_file.stem}_chunk_{i}")
    
    if not all_chunks:
        print("\n❌ No chunks to ingest!")
        return
    
    print("\n" + "=" * 50)
    print(f"Total chunks to ingest: {len(all_chunks)}")
    print("Ingesting into ChromaDB...")
    
    # Add to ChromaDB
    chroma_manager.add_documents(
        texts=all_chunks,
        metadatas=all_metadatas,
        ids=all_ids
    )
    
    print("=" * 50)
    print("✅ Ingestion complete!")
    print(f"Total documents in ChromaDB: {chroma_manager.collection.count()}")
    print("=" * 50)

def reset_database():
    """Reset the ChromaDB collection (delete all documents)"""
    print("⚠️  WARNING: This will delete all documents from ChromaDB!")
    response = input("Are you sure? (yes/no): ")
    
    if response.lower() == "yes":
        chroma_manager.reset_collection()
        print("✅ Database reset complete!")
    else:
        print("❌ Reset cancelled")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Ingest PDF documents into ChromaDB")
    parser.add_argument(
        "--documents-dir",
        default="./documents",
        help="Directory containing PDF files (default: ./documents)"
    )
    parser.add_argument(
        "--reset",
        action="store_true",
        help="Reset the database before ingesting"
    )
    
    args = parser.parse_args()
    
    if args.reset:
        reset_database()
    
    ingest_pdfs(args.documents_dir)
