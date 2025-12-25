from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

class GroqLLM:
    def __init__(self):
        load_dotenv()
        self.groq_api_key = os.getenv("GROQ_API_KEY")

        if not self.groq_api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")

    def get_llm(self):
        try:
            llm = ChatGroq(
                api_key=self.groq_api_key,
                model="llama-3.3-70b-versatile",
                temperature=0.2
            )
            return llm
        except Exception as e:
            raise ValueError(f"Error occurred while initializing Groq LLM: {e}")
