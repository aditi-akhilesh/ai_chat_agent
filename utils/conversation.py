"""
Conversation management utilities.
"""
from typing import List, Dict
from datetime import datetime
import json
import os
from config.settings import settings


class ConversationManager:
    """Manages conversation history and context."""

    def __init__(self):
        """Initialize the conversation manager."""
        self.messages: List[Dict[str, str]] = []
        self.session_start = datetime.now()
        self._add_system_message()

    def _add_system_message(self):
        """Add the system prompt to the conversation."""
        self.messages.append({
            'role': 'system',
            'content': settings.SYSTEM_PROMPT
        })

    def add_user_message(self, content: str):
        """
        Add a user message to the conversation history.

        Args:
            content: The user's message content
        """
        self.messages.append({
            'role': 'user',
            'content': content
        })
        self._trim_history()

    def add_assistant_message(self, content: str):
        """
        Add an assistant message to the conversation history.

        Args:
            content: The assistant's message content
        """
        self.messages.append({
            'role': 'assistant',
            'content': content
        })
        self._trim_history()

    def _trim_history(self):
        """Trim conversation history to maximum allowed length."""
        # Keep system message + recent messages
        max_messages = settings.MAX_CONVERSATION_HISTORY
        if len(self.messages) > max_messages + 1:  # +1 for system message
            # Keep system message and recent messages
            self.messages = [self.messages[0]] + self.messages[-(max_messages):]

    def get_messages(self) -> List[Dict[str, str]]:
        """
        Get all messages in the conversation.

        Returns:
            List of message dictionaries
        """
        return self.messages

    def clear_history(self):
        """Clear conversation history and reset."""
        self.messages = []
        self._add_system_message()
        self.session_start = datetime.now()

    def save_conversation(self, filename: str = None):
        """
        Save the conversation to a JSON file.

        Args:
            filename: Optional filename, defaults to timestamp-based name
        """
        if filename is None:
            timestamp = self.session_start.strftime("%Y%m%d_%H%M%S")
            filename = f"conversation_{timestamp}.json"

        # Create conversations directory if it doesn't exist
        os.makedirs('conversations', exist_ok=True)
        filepath = os.path.join('conversations', filename)

        conversation_data = {
            'session_start': self.session_start.isoformat(),
            'session_end': datetime.now().isoformat(),
            'messages': self.messages
        }

        with open(filepath, 'w') as f:
            json.dump(conversation_data, f, indent=2)

        return filepath
