from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

print(f"Testing Groq with key: {api_key[:10]}...")
client = Groq(api_key=api_key)

try:
    completion = client.chat.completions.create(
        model="llama-3.1-70b-versatile",
        messages=[{"role": "user", "content": "Say hello"}],
    )
    print("Response:", completion.choices[0].message.content)
except Exception as e:
    print(f"Error: {e}")
    # Print models available
    try:
        print("\nAvailable models:")
        models = client.models.list()
        for model in models.data:
            print(f"- {model.id}")
    except:
        print("Could not list models")
