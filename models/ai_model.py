"""
AI Model wrapper for handling different AI providers.
"""
from typing import List, Dict
from config.settings import settings


class AIModel:
    """Wrapper class for AI model interactions."""

    def __init__(self):
        """Initialize the AI model based on configured provider."""
        self.provider = settings.AI_PROVIDER
        self.client = None

        if self.provider == 'openai':
            from openai import OpenAI
            self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
            self.model = settings.OPENAI_MODEL
        elif self.provider == 'anthropic':
            from anthropic import Anthropic
            self.client = Anthropic(api_key=settings.ANTHROPIC_API_KEY)
            self.model = settings.ANTHROPIC_MODEL
        else:
            raise ValueError(f"Unsupported AI provider: {self.provider}")

    def generate_response(self, messages: List[Dict[str, str]]) -> str:
        """
        Generate a response from the AI model.

        Args:
            messages: List of message dictionaries with 'role' and 'content' keys

        Returns:
            The generated response text
        """
        try:
            if self.provider == 'openai':
                return self._generate_openai_response(messages)
            elif self.provider == 'anthropic':
                return self._generate_anthropic_response(messages)
        except Exception as e:
            return f"I'm sorry, I'm having trouble processing that right now. Error: {str(e)}"

    def _generate_openai_response(self, messages: List[Dict[str, str]]) -> str:
        """Generate response using OpenAI API."""
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=settings.TEMPERATURE,
            max_tokens=settings.MAX_TOKENS
        )
        return response.choices[0].message.content

    def _generate_anthropic_response(self, messages: List[Dict[str, str]]) -> str:
        """Generate response using Anthropic API."""
        # Anthropic expects system message separately
        system_message = ""
        user_messages = []

        for msg in messages:
            if msg['role'] == 'system':
                system_message = msg['content']
            else:
                user_messages.append(msg)

        response = self.client.messages.create(
            model=self.model,
            system=system_message,
            messages=user_messages,
            temperature=settings.TEMPERATURE,
            max_tokens=settings.MAX_TOKENS
        )
        return response.content[0].text
