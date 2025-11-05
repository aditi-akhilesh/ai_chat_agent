# AI Venting Chatbot 🤖💙

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![AI](https://img.shields.io/badge/AI-Powered-orange?style=for-the-badge)

## 📋 Project Overview

AI Venting Chatbot is a compassionate AI companion designed to provide a safe, judgment-free space for users to express their feelings and emotions. Built with empathy at its core, this chatbot offers supportive, understanding responses to help users process their emotions through conversation.

## ✨ Features

- **Empathetic Listening**: Provides active, non-judgmental listening to help users express their feelings
- **Context-Aware Support**: Maintains conversation context for meaningful, coherent interactions
- **Emotional Validation**: Validates feelings without minimizing or dismissing user emotions
- **Safe Space**: Creates a judgment-free environment for emotional expression
- **Multiple AI Providers**: Supports both OpenAI and Anthropic AI models
- **Conversation Management**: Save, clear, and manage conversation history
- **User-Friendly CLI**: Colorful, intuitive command-line interface
- **Privacy-Focused**: Conversations can be saved locally for personal reflection

## 🛠️ Technologies Used

- **Python 3.7+**: Core programming language
- **OpenAI API**: GPT models for intelligent, empathetic responses
- **Anthropic API**: Claude models as an alternative AI provider
- **Colorama**: Cross-platform colored terminal output
- **python-dotenv**: Environment variable management

## 🚀 Getting Started

### Prerequisites

```bash
Python 3.7+
pip (Python package manager)
```

### Installation

1. Clone the repository:
```bash
git clone https://github.com/aditi-akhilesh/ai_chat_agent.git
cd ai_chat_agent
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure your environment:
```bash
cp .env.example .env
```

4. Edit `.env` file and add your API key:
   - For OpenAI: Add your `OPENAI_API_KEY`
   - For Anthropic: Add your `ANTHROPIC_API_KEY`
   - Set `AI_PROVIDER` to either `openai` or `anthropic`

### Getting API Keys

**OpenAI:**
1. Visit [OpenAI Platform](https://platform.openai.com/)
2. Sign up or log in
3. Go to API Keys section and create a new key

**Anthropic:**
1. Visit [Anthropic Console](https://console.anthropic.com/)
2. Sign up or log in
3. Go to API Keys and create a new key

### Usage

Start the chatbot:
```bash
python chat_agent.py
```

**Available Commands:**
- `/quit` - End the conversation and exit
- `/clear` - Clear conversation history and start fresh
- `/save` - Save the current conversation to a file
- `/help` - Show available commands

**Example Conversation:**
```
You: I've been feeling really stressed lately with work...
AI: I hear you. Work stress can be really overwhelming...
```

## 💡 Use Cases

- **Emotional Support**: A safe space to vent frustrations and feelings
- **Stress Relief**: Process daily stressors through conversation
- **Self-Reflection**: Work through thoughts and emotions
- **Mental Health Support**: Complement to professional therapy (not a replacement)
- **Daily Check-ins**: Regular emotional wellness conversations
- **Journaling Alternative**: Interactive way to process feelings

**Note**: This chatbot is designed for emotional support and venting, but it is NOT a replacement for professional mental health care. If you're experiencing a crisis, please contact a mental health professional or crisis helpline.

## 🔧 Configuration

Customize the chatbot's behavior by editing the `.env` file:

```bash
# Choose AI provider (openai or anthropic)
AI_PROVIDER=openai

# API Keys
OPENAI_API_KEY=your_key_here
ANTHROPIC_API_KEY=your_key_here

# Model Selection
OPENAI_MODEL=gpt-3.5-turbo  # or gpt-4, gpt-4-turbo-preview
ANTHROPIC_MODEL=claude-3-sonnet-20240229  # or claude-3-opus-20240229

# Chat Settings
MAX_CONVERSATION_HISTORY=20  # Number of messages to keep in context
TEMPERATURE=0.7  # Creativity (0.0-1.0, higher = more creative)
MAX_TOKENS=500  # Maximum response length
```

## 📊 Project Structure

```
ai_chat_agent/
├── chat_agent.py       # Main application file
├── models/             # AI model implementations
├── utils/              # Utility functions
├── config/             # Configuration files
└── requirements.txt    # Project dependencies
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is open source and available under the MIT License.

## 👤 Author

**Aditi Akhilesh**
- GitHub: [@aditi-akhilesh](https://github.com/aditi-akhilesh)
- LinkedIn: [aditi-akhilesh](https://www.linkedin.com/in/aditi-akhilesh/)

## 🌟 Acknowledgments

- Built with modern NLP and AI technologies
- Inspired by conversational AI research
- Thanks to the open source AI community

---

⭐ Star this repository if you find it helpful!
