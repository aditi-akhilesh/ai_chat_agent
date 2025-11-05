#!/usr/bin/env python3
"""
AI Venting Chatbot - A compassionate AI companion for emotional support.

This chatbot provides a safe space for users to vent their feelings and
receive empathetic, supportive responses.
"""
import sys
from colorama import Fore, Style, init
from models.ai_model import AIModel
from utils.conversation import ConversationManager
from config.settings import settings


# Initialize colorama for cross-platform colored terminal text
init(autoreset=True)


class VentingChatbot:
    """Main chatbot class for the venting application."""

    def __init__(self):
        """Initialize the venting chatbot."""
        self.conversation = ConversationManager()
        self.ai_model = None
        self.running = False

    def initialize(self):
        """Initialize the AI model and validate settings."""
        try:
            settings.validate()
            self.ai_model = AIModel()
            return True
        except ValueError as e:
            print(f"{Fore.RED}Configuration Error: {str(e)}{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Please check your .env file and ensure API keys are set.{Style.RESET_ALL}")
            return False

    def print_welcome(self):
        """Print welcome message."""
        print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}    Welcome to AI Venting Chatbot - Your Safe Space{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")
        print(f"{Fore.GREEN}Hello! I'm here to listen to whatever you need to share.{Style.RESET_ALL}")
        print(f"{Fore.GREEN}Feel free to express your feelings openly and honestly.{Style.RESET_ALL}")
        print(f"{Fore.GREEN}This is a judgment-free zone.{Style.RESET_ALL}\n")
        print(f"{Fore.YELLOW}Commands:{Style.RESET_ALL}")
        print(f"  {Fore.YELLOW}/quit{Style.RESET_ALL} - End the conversation")
        print(f"  {Fore.YELLOW}/clear{Style.RESET_ALL} - Clear conversation history")
        print(f"  {Fore.YELLOW}/save{Style.RESET_ALL} - Save conversation to file")
        print(f"  {Fore.YELLOW}/help{Style.RESET_ALL} - Show available commands\n")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")

    def print_help(self):
        """Print help message."""
        print(f"\n{Fore.YELLOW}Available Commands:{Style.RESET_ALL}")
        print(f"  {Fore.YELLOW}/quit{Style.RESET_ALL} - End the conversation and exit")
        print(f"  {Fore.YELLOW}/clear{Style.RESET_ALL} - Clear conversation history and start fresh")
        print(f"  {Fore.YELLOW}/save{Style.RESET_ALL} - Save the current conversation to a file")
        print(f"  {Fore.YELLOW}/help{Style.RESET_ALL} - Show this help message\n")

    def handle_command(self, user_input: str) -> bool:
        """
        Handle special commands.

        Args:
            user_input: The user's input

        Returns:
            True if should continue, False if should quit
        """
        command = user_input.lower().strip()

        if command == '/quit':
            print(f"\n{Fore.CYAN}Thank you for sharing with me today.{Style.RESET_ALL}")
            print(f"{Fore.CYAN}Remember, it's okay to ask for help when you need it.{Style.RESET_ALL}")
            print(f"{Fore.CYAN}Take care of yourself! 💙{Style.RESET_ALL}\n")
            return False

        elif command == '/clear':
            self.conversation.clear_history()
            print(f"\n{Fore.GREEN}Conversation cleared. Let's start fresh!{Style.RESET_ALL}\n")

        elif command == '/save':
            try:
                filepath = self.conversation.save_conversation()
                print(f"\n{Fore.GREEN}Conversation saved to: {filepath}{Style.RESET_ALL}\n")
            except Exception as e:
                print(f"\n{Fore.RED}Error saving conversation: {str(e)}{Style.RESET_ALL}\n")

        elif command == '/help':
            self.print_help()

        else:
            print(f"\n{Fore.RED}Unknown command. Type /help for available commands.{Style.RESET_ALL}\n")

        return True

    def get_user_input(self) -> str:
        """
        Get input from the user.

        Returns:
            The user's input string
        """
        try:
            print(f"{Fore.MAGENTA}You: {Style.RESET_ALL}", end="")
            user_input = input().strip()
            return user_input
        except (EOFError, KeyboardInterrupt):
            print(f"\n\n{Fore.CYAN}Goodbye! Take care! 💙{Style.RESET_ALL}\n")
            sys.exit(0)

    def process_message(self, user_input: str):
        """
        Process a user message and generate a response.

        Args:
            user_input: The user's message
        """
        # Add user message to conversation
        self.conversation.add_user_message(user_input)

        # Show thinking indicator
        print(f"\n{Fore.CYAN}AI: {Style.RESET_ALL}", end="", flush=True)
        print(f"{Fore.CYAN}(thinking...){Style.RESET_ALL}", end="\r", flush=True)

        # Generate response
        try:
            response = self.ai_model.generate_response(
                self.conversation.get_messages()
            )

            # Clear thinking indicator and print response
            print(f"{Fore.CYAN}AI: {Style.RESET_ALL}{response}\n")

            # Add assistant message to conversation
            self.conversation.add_assistant_message(response)

        except Exception as e:
            print(f"{Fore.RED}AI: I'm sorry, I'm having trouble right now. Error: {str(e)}{Style.RESET_ALL}\n")

    def run(self):
        """Run the main chatbot loop."""
        if not self.initialize():
            return

        self.print_welcome()
        self.running = True

        while self.running:
            user_input = self.get_user_input()

            # Skip empty inputs
            if not user_input:
                continue

            # Handle commands
            if user_input.startswith('/'):
                self.running = self.handle_command(user_input)
                continue

            # Process regular messages
            self.process_message(user_input)


def main():
    """Main entry point for the application."""
    chatbot = VentingChatbot()
    chatbot.run()


if __name__ == "__main__":
    main()
