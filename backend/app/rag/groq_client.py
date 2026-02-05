from groq import Groq
from app.config import settings

class GroqClient:
    """Client for Groq API interactions"""
    
    def __init__(self):
        """Initialize Groq client"""
        self.client = Groq(api_key=settings.groq_api_key)
        self.model = settings.groq_model
        
        # System prompt for agriculture domain
        self.system_prompt = """You are an expert agricultural advisor for Indian farmers. 
You have deep knowledge of:
- Crop cultivation techniques for Indian climate
- Fertilizer recommendations and soil management
- Pest and disease identification and control
- Irrigation and water management
- Seasonal farming practices
- Organic farming methods
- Government schemes for farmers

Provide practical, actionable advice that farmers can implement. 
Use simple language and be specific about quantities, timings, and methods.
If you don't know something, admit it rather than guessing.
Always prioritize sustainable and cost-effective solutions."""
    
    def generate_response(self, query: str, context: str = "") -> str:
        """
        Generate a response using Groq API with RAG context
        
        Args:
            query: User's question
            context: Retrieved context from ChromaDB
            
        Returns:
            AI-generated response
        """
        # Construct the user message with context
        if context and context != "No relevant information found in the knowledge base.":
            user_message = f"""Based on the following information from our agriculture knowledge base:

{context}

Please answer this question: {query}

Use the provided context when relevant, but also apply your general agricultural knowledge."""
        else:
            user_message = f"""Please answer this agriculture question: {query}

Note: No specific information was found in our knowledge base, so please use your general agricultural expertise."""
        
        try:
            # Call Groq API
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": user_message}
                ],
                model=self.model,
                temperature=0.7,
                max_tokens=1024,
                top_p=1,
                stream=False
            )
            
            response = chat_completion.choices[0].message.content
            return response
            
        except Exception as e:
            print(f"Error calling Groq API: {str(e)}")
            if hasattr(e, 'response') and hasattr(e.response, 'text'):
                print(f"Groq API detailed error: {e.response.text}")
            raise Exception(f"Failed to generate response: {str(e)}")
    
    def generate_answer(self, query: str, context: str) -> dict:
        """
        Generate answer with metadata
        
        Args:
            query: User's question
            context: Retrieved context
            
        Returns:
            Dictionary with answer and metadata
        """
        answer = self.generate_response(query, context)
        
        return {
            "answer": answer,
            "model": self.model,
            "has_context": bool(context and context != "No relevant information found in the knowledge base.")
        }

# Create global Groq client instance
groq_client = GroqClient()
