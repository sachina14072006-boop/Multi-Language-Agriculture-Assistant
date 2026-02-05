from sentence_transformers import SentenceTransformer
from app.config import settings

class EmbeddingModel:
    """Wrapper for Sentence Transformers embedding model"""
    
    def __init__(self):
        """Initialize the embedding model"""
        print(f"Loading embedding model: {settings.embedding_model}")
        self.model = SentenceTransformer(settings.embedding_model)
        print("Embedding model loaded successfully!")
    
    def embed_text(self, text: str) -> list:
        """
        Generate embeddings for a single text
        
        Args:
            text: Input text to embed
            
        Returns:
            List of float values representing the embedding
        """
        embedding = self.model.encode(text, convert_to_numpy=True)
        return embedding.tolist()
    
    def embed_texts(self, texts: list) -> list:
        """
        Generate embeddings for multiple texts
        
        Args:
            texts: List of input texts to embed
            
        Returns:
            List of embeddings
        """
        embeddings = self.model.encode(texts, convert_to_numpy=True)
        return embeddings.tolist()

# Create global embedding model instance
embedding_model = EmbeddingModel()
