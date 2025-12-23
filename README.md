# Tourism Bot - Powered by Mistral AI

A conversational AI-powered tourism assistant that helps travelers plan trips, discover destinations, and get travel recommendations.

## Features

- 🌍 **Global Destination Knowledge**: Information about popular tourist destinations worldwide
- 💡 **Travel Tips**: Budget advice, safety tips, and travel recommendations
- 🗓️ **Best Times to Visit**: Seasonal information and optimal travel periods
- 🏨 **Accommodation & Transport**: Suggestions for stays and transportation options
- 💬 **Multi-turn Conversations**: Context-aware responses that remember your preferences
- 🤖 **AI-Powered**: Built with Mistral AI's large language models

## Project Structure

```
tourismbot/
├── venv/                      # Virtual environment
├── tourism_bot.py             # Main bot implementation
├── config.py                  # Configuration settings
├── examples.py                # Example queries and demos
└── README.md                  # This file
```

## Installation

### Prerequisites
- Python 3.8 or higher
- Mistral AI API key (provided in config.py)

### Setup

1. **Create and activate virtual environment** (already done):
```bash
python -m venv venv
.\venv\Scripts\Activate.ps1  # On Windows
source venv/bin/activate      # On macOS/Linux
```

2. **Install dependencies**:
```bash
pip install mistralai
```

## Usage

### Interactive Chat Mode

Run the bot in interactive mode to have a conversation:

```bash
python tourism_bot.py
```

Example interaction:
```
Welcome to Tourism Bot powered by Mistral AI!
============================================================

Ask me anything about travel, tourism, and destinations!
Type 'quit' to exit the chat.

You: What are the best places to visit in Japan?
Tourism Bot: Japan is a fascinating destination with diverse attractions...

You: What's the best time to visit?
Tourism Bot: The best times to visit Japan are...

You: quit
```

### Using as a Module

Import the bot in your own Python scripts:

```python
from tourism_bot import tourism_bot_chat

# Single query
response, history = tourism_bot_chat("Tell me about Paris")
print(response)

# Multi-turn conversation
response1, history = tourism_bot_chat("What about beaches in Bali?")
response2, history = tourism_bot_chat("How much does it cost?", history)
```

### Running Examples

```bash
python examples.py
```

This will run a series of pre-defined tourism queries demonstrating the bot's capabilities.

## Configuration

Edit `config.py` to customize:
- `MISTRAL_API_KEY`: Your Mistral AI API key
- `MODEL_NAME`: The Mistral model to use (default: `mistral-large-latest`)
- `SYSTEM_PROMPT`: The system instructions for the bot
- `TEMPERATURE`: Model temperature for response creativity (0-1)

## Example Queries

Try asking the bot:
- "What are the best time and places to visit Paris?"
- "I'm looking for budget-friendly destinations in Southeast Asia"
- "What are the top attractions in Tokyo?"
- "Tell me about the best beaches in the Caribbean"
- "What are adventure activities I can do in Nepal?"
- "How do I plan a 2-week Europe trip?"

## API Information

This bot uses Mistral AI's API. For more information:
- [Mistral AI Documentation](https://docs.mistral.ai/)
- [Mistral AI Website](https://mistral.ai/)

## Features Implemented

✅ Real-time conversation with Mistral AI  
✅ Context-aware responses (conversation history)  
✅ Interactive CLI interface  
✅ Modular design for easy integration  
✅ Example queries and demos  
✅ Configuration management  

## Troubleshooting

### API Key Error
If you get an authentication error:
1. Check your API key in `config.py`
2. Ensure the API key is valid and active
3. Verify your internet connection

### Response Timeout
If the bot takes too long to respond:
1. Check your internet connection
2. Verify Mistral AI services are running
3. Try a simpler query first

## Future Enhancements

- Web interface with Flask/FastAPI
- Database integration for caching popular queries
- User preferences and saved itineraries
- Real-time booking integration
- Multi-language support
- Image search for destinations
- Weather and currency information

## License

This project uses the Mistral AI API. Please follow Mistral AI's terms of service.

## Support

For issues or questions, please check:
1. The Mistral AI documentation
2. Your API key and rate limits
3. Your internet connection and firewall settings
