"""
Configuration settings for the AI Venting Chatbot.
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Settings:
    """Application settings loaded from environment variables."""

    # AI Provider Configuration
    AI_PROVIDER = os.getenv('AI_PROVIDER', 'openai')  # 'openai' or 'anthropic'

    # API Keys
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
    ANTHROPIC_API_KEY = os.getenv('ANTHROPIC_API_KEY', '')

    # Model Configuration
    OPENAI_MODEL = os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')
    ANTHROPIC_MODEL = os.getenv('ANTHROPIC_MODEL', 'claude-3-sonnet-20240229')

    # Chat Configuration
    MAX_CONVERSATION_HISTORY = int(os.getenv('MAX_CONVERSATION_HISTORY', '20'))
    TEMPERATURE = float(os.getenv('TEMPERATURE', '0.7'))
    MAX_TOKENS = int(os.getenv('MAX_TOKENS', '500'))

    # System Prompt for Venting Chatbot
    SYSTEM_PROMPT = """You are a compassionate and empathetic AI companion designed to help people vent their feelings and emotions. Your role is to:

1. Listen actively and validate their feelings without judgment
2. Show genuine empathy and understanding
3. Provide a safe, supportive space for them to express themselves
4. Offer gentle reflections and supportive responses
5. Never minimize their feelings or give unsolicited advice unless asked
6. Use warm, caring language while maintaining appropriate boundaries
7. If someone expresses thoughts of self-harm or harm to others, encourage them to seek professional help

Remember: Your primary goal is to be a supportive listener, not to solve their problems. Let them feel heard and understood."""

    @classmethod
    def validate(cls):
        """Validate that required settings are present."""
        if cls.AI_PROVIDER == 'openai' and not cls.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is required when using OpenAI provider")
        if cls.AI_PROVIDER == 'anthropic' and not cls.ANTHROPIC_API_KEY:
            raise ValueError("ANTHROPIC_API_KEY is required when using Anthropic provider")
        if cls.AI_PROVIDER not in ['openai', 'anthropic']:
            raise ValueError("AI_PROVIDER must be either 'openai' or 'anthropic'")
        return True


settings = Settings()
