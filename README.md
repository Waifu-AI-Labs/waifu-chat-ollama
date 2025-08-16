# Waifu Chat - Ollama Pipeline

A complete Ollama-powered anime waifu chatbot with both web interface and CLI support.

## Features

- 🌸 **Anime Waifu Character**: Configurable personality and responses
- 🤖 **Ollama Integration**: Local AI model support with customizable models
- 🌐 **Web Interface**: Beautiful, responsive chat UI
- 💻 **CLI Interface**: Terminal-based chat for power users
- 📱 **Conversation History**: Persistent chat memory
- 🎨 **Customizable**: Easy character and model configuration

## Prerequisites

1. **Ollama**: Install from [ollama.ai](https://ollama.ai)
2. **Python 3.8+**: Required for running the application

## Quick Start

### 1. Install Ollama and Models

```powershell
# Install Ollama (if not already installed)
# Download from: https://ollama.ai

# Pull a model (choose one)
ollama pull llama2          # Recommended for general use
ollama pull mistral         # Alternative option
ollama pull codellama       # For coding-focused conversations

# Start Ollama server
ollama serve
```

### 2. Set Up Python Environment

```powershell
# Clone or navigate to the project directory
cd "c:\Users\Gafoor\Desktop\waifu2"

# Create virtual environment (optional but recommended)
python -m venv venv
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Your Waifu

Edit the `.env` file to customize your character:

```env
# Ollama API Configuration
OLLAMA_API_URL=http://localhost:11434/api/generate
OLLAMA_MODEL=llama2

# Waifu Character Configuration
WAIFU_NAME=Sakura
WAIFU_PERSONALITY=cheerful and supportive anime girl
WAIFU_GREETING=Konnichiwa! I'm so happy to chat with you today! (´｡• ᵕ •｡`)

# Server Configuration
FLASK_PORT=5000
FLASK_DEBUG=True
```

### 4. Run the Application

#### Web Interface (Recommended)
```powershell
python app.py
```
Then open: http://localhost:5000

#### CLI Interface
```powershell
python chat_cli.py
```

## Usage

### Web Interface Commands
- **Type messages normally** to chat with your waifu
- **Check Status** button to verify Ollama connection
- **Clear Chat** button to reset conversation history

### CLI Commands
- `/help` - Show available commands
- `/status` - Check system status
- `/clear` - Clear conversation history
- `/models` - List available Ollama models
- `/switch <model>` - Switch to different model
- `/save` - Save conversation to file
- `/quit` - Exit the chat

## File Structure

```
waifu2/
├── app.py                 # Flask web server
├── chat_cli.py           # Command-line interface
├── ollama_client.py      # Ollama API client
├── waifu_character.py    # Character personality and prompts
├── requirements.txt      # Python dependencies
├── .env                  # Configuration file
├── templates/
│   └── index.html       # Web interface
└── conversation_history.json  # Chat history (auto-generated)
```

## Customization

### Character Personalities

Edit `waifu_character.py` to modify:
- Character traits and behavior
- Response style and language patterns
- Conversation prompts and context

### Adding New Models

1. Pull the model: `ollama pull <model-name>`
2. Update `.env` file: `OLLAMA_MODEL=<model-name>`
3. Restart the application

### Popular Models for Waifus
- `llama2` - Good balance of creativity and coherence
- `mistral` - More creative and expressive
- `neural-chat` - Optimized for conversational AI
- `vicuna` - Fine-tuned for helpful responses

## Troubleshooting

### "Cannot connect to Ollama"
- Ensure Ollama is running: `ollama serve`
- Check if the port 11434 is available
- Verify the model is pulled: `ollama list`

### Web interface not loading
- Check if port 5000 is available
- Try a different port in `.env`: `FLASK_PORT=8000`
- Ensure all dependencies are installed

### Character not responding properly
- Verify the model supports conversational AI
- Check conversation history isn't too long
- Try clearing chat history with `/clear`

## Advanced Configuration

### Custom System Prompts
Edit the `_build_system_prompt()` method in `waifu_character.py` to create unique personalities.

### API Settings
Modify `ollama_client.py` to adjust:
- Temperature (creativity level)
- Max tokens (response length)
- Top-p sampling
- Other model parameters

## Development

### Running in Development Mode
```powershell
# Enable debug mode
$env:FLASK_DEBUG = "True"
python app.py
```

### Adding Features
- Character system: Modify `waifu_character.py`
- API endpoints: Edit `app.py`
- UI changes: Update `templates/index.html`
- CLI features: Enhance `chat_cli.py`

## License

This project is open source. Feel free to modify and distribute.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

---

Enjoy chatting with your AI waifu! 🌸✨
