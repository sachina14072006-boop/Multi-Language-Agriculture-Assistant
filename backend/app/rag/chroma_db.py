import chromadb
from chromadb.config import Settings as ChromaSettings
from app.config import settings
from app.rag.embeddings import embedding_model

class ChromaDBManager:
    """Manager for ChromaDB operations"""
    
    def __init__(self):
        """Initialize ChromaDB client and collection"""
        print(f"Initializing ChromaDB at: {settings.chroma_db_path}")
        
        # Create ChromaDB client with persistent storage
        self.client = chromadb.PersistentClient(
            path=settings.chroma_db_path,
            settings=ChromaSettings(
                anonymized_telemetry=False,
                allow_reset=True
            )
        )
        
        # Get or create collection
        self.collection = self.client.get_or_create_collection(
            name=settings.chroma_collection_name,
            metadata={"description": "Agriculture knowledge base for Indian farmers"}
        )
        
        print(f"ChromaDB initialized! Collection: {settings.chroma_collection_name}")
        print(f"Current document count: {self.collection.count()}")
    
    def add_documents(self, texts: list, metadatas: list = None, ids: list = None):
        """
        Add documents to the collection
        
        Args:
            texts: List of text chunks to add
            metadatas: Optional list of metadata dicts for each chunk
            ids: Optional list of unique IDs for each chunk
        """
        if not texts:
            return
        
        # Generate embeddings
        embeddings = embedding_model.embed_texts(texts)
        
        # Generate IDs if not provided
        if ids is None:
            ids = [f"doc_{i}" for i in range(len(texts))]
        
        # Add to collection
        self.collection.add(
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas,
            ids=ids
        )
        
        print(f"Added {len(texts)} documents to ChromaDB")
    
    def search(self, query: str, n_results: int = None) -> dict:
        """
        Search for relevant documents
        
        Args:
            query: Search query text
            n_results: Number of results to return (default from settings)
            
        Returns:
            Dictionary with search results
        """
        if n_results is None:
            n_results = settings.max_context_chunks
        
        # Generate query embedding
        query_embedding = embedding_model.embed_text(query)
        
        # Search collection
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        
        return results
    
    def get_context_for_query(self, query: str) -> str:
        """
        Get formatted context string for a query
        
        Args:
            query: User's question
            
        Returns:
            Formatted context string from relevant documents
        """
        results = self.search(query)
        
        if not results['documents'] or not results['documents'][0]:
            return "No relevant information found in the knowledge base."
        
        # Format context from search results
        contexts = results['documents'][0]
        context_text = "\n\n".join([f"Context {i+1}: {ctx}" for i, ctx in enumerate(contexts)])
        
        return context_text
    
    def reset_collection(self):
        """Reset the collection (delete all documents)"""
        self.client.delete_collection(name=settings.chroma_collection_name)
        self.collection = self.client.create_collection(
            name=settings.chroma_collection_name,
            metadata={"description": "Agriculture knowledge base for Indian farmers"}
        )
        print("Collection reset successfully!")

# Create global ChromaDB manager instance
chroma_manager = ChromaDBManager()
