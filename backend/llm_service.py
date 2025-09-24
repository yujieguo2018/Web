from openai import AsyncOpenAI
from typing import List
from config import settings
from models import ChatMessage

class LLMService:
    def __init__(self):
        if settings.OPENAI_API_KEY:
            self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        else:
            print("Warning: OPENAI_API_KEY not found. Using mock responses.")
            self.client = None
    
    async def generate_response(self, user_message: str, conversation_history: List[ChatMessage]) -> str:
        """Generate a response using OpenAI API or mock response"""
        
        if not self.client:
            # Mock response for development
            return f"Hello! I'm your AI assistant. You said: '{user_message}'. How can I help you today?"
        
        try:
            # Prepare messages for OpenAI
            messages = []
            
            # Add system message
            messages.append({
                "role": "system",
                "content": "You are a helpful AI assistant. Provide clear, concise, and helpful responses."
            })
            
            # Add conversation history
            for msg in conversation_history[-10:]:  # Limit to last 10 messages
                messages.append({
                    "role": msg.role,
                    "content": msg.content
                })
            
            # Add current user message
            messages.append({
                "role": "user",
                "content": user_message
            })
            
            # Call OpenAI API
            response = await self.client.chat.completions.create(
                model=settings.LLM_MODEL,
                messages=messages,
                max_tokens=settings.MAX_TOKENS,
                temperature=settings.TEMPERATURE
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"Error calling OpenAI API: {e}")
            return f"I'm sorry, I encountered an error: {str(e)}"

llm_service = LLMService()
