# 🌤️ Weather AI Agent

An intelligent weather assistant built with **open-source tools** to demonstrate agentic AI application development. Combines AWS Bedrock (Claude) with LangChain framework, OpenWeatherMap API, and Langfuse observability.

**Built with Open Source:**
- 🔗 [LangChain](https://github.com/langchain-ai/langchain) - Agent framework and orchestration
- 📊 [Langfuse](https://github.com/langfuse/langfuse) - LLM observability and tracing
- 🌐 [OpenWeatherMap](https://openweathermap.org/) - Weather data API
- 🐍 Python ecosystem (requests, python-dotenv, pytz)

## ✨ Features

- 🤖 **AI-Powered Conversations** - Natural language interactions using AWS Bedrock (Claude 3)
- 🌤️ **Real-Time Weather** - Current weather data via OpenWeatherMap API
- 🕐 **Time & Date Tools** - Get current time/date for any timezone
- 📊 **Open Source Observability** - Full tracing and monitoring with Langfuse
- 💬 **Conversation Memory** - Context-aware multi-turn conversations
- 🔧 **ReAct Agent Pattern** - LangChain's reasoning and action loop for complex queries
- 🛠️ **Extensible Architecture** - Easy to add new tools and capabilities

## 🚀 Quick Start

### Automated Setup

```bash
chmod +x setup.sh
./setup.sh
```

The setup script will:
- Create a virtual environment
- Install dependencies
- Configure API keys interactively
- Test the agent

### Manual Setup

1. **Clone and setup environment**
```bash
git clone <your-repo-url>
cd weather-agent
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

2. **Configure environment variables**
```bash
cp .env.example .env
```

Edit `.env` with your credentials:
- AWS credentials (for Bedrock access)
- OpenWeatherMap API key ([Get one free](https://openweathermap.org/api))
- Langfuse keys (optional, for observability)

3. **Run the agent**
```bash
python agent.py
```

## 📋 Requirements

- Python 3.10+ (recommended) or Python 3.9+
  - Note: Python 3.9 support in AWS SDK will end April 2026
- AWS account with Bedrock access
- OpenWeatherMap API key
- (Optional) Langfuse account for observability

## 🔑 API Keys Setup

### AWS Bedrock
1. Create an AWS account
2. Enable Bedrock access in your region
3. Create IAM credentials with Bedrock permissions
4. Add to `.env`: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION`

### OpenWeatherMap
1. Sign up at [openweathermap.org](https://openweathermap.org/)
2. Generate a free API key
3. Add to `.env`: `WEATHER_API_KEY`

### Langfuse (Optional)
1. Sign up at [langfuse.com](https://langfuse.com/)
2. Create a project and get API keys
3. Add to `.env`: `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY`

## 💬 Usage Examples

```
You: What's the weather in Tokyo?
Agent: [Fetches and displays current weather for Tokyo]

You: What time is it there?
Agent: [Shows current time in Tokyo timezone]

You: How about the weather in London?
Agent: [Fetches weather for London, remembers context]
```

**Commands:**
- `reset` - Clear conversation memory
- `quit` or `exit` - Exit the application

## 🏗️ Project Structure

```
weather-agent/
├── agent.py           # Main CLI application
├── weather_agent.py   # Agent class with LangChain integration
├── tools.py           # Weather, time, and date tools
├── requirements.txt   # Python dependencies
├── setup.sh          # Automated setup script
├── .env.example      # Environment template
└── README.md         # This file
```

## 🛠️ Development

### Adding New Tools

Edit `tools.py` to add new tools:

```python
from langchain.tools import Tool

def my_tool(input: str) -> str:
    # Your tool logic
    return result

tool = Tool(
    name="my_tool",
    func=my_tool,
    description="Tool description for the agent"
)

ALL_TOOLS.append(tool)
```

### Customizing the Agent

Edit `weather_agent.py` to modify:
- Model parameters (temperature, max_tokens)
- Agent prompt template
- Memory configuration
- Tool selection

## 🌟 Why This Stack?

This project demonstrates how to build production-ready agentic AI applications using **open-source tools**:

- **LangChain**: Industry-standard framework for building LLM applications with agents, tools, and memory
- **Langfuse**: Open-source LLM observability platform for debugging, monitoring, and improving AI applications
- **OpenWeatherMap**: Accessible weather data API with free tier
- **Python**: Rich ecosystem of open-source libraries

The combination provides transparency, flexibility, and community support while integrating with enterprise LLM providers like AWS Bedrock.

## 🐛 Troubleshooting

**Import errors**: Ensure virtual environment is activated and dependencies installed
```bash
source venv/bin/activate
pip install -r requirements.txt
```

**AWS Bedrock access denied**: Verify IAM permissions and Bedrock is enabled in your region

**Weather API errors**: Check your OpenWeatherMap API key is valid and active

**Langfuse connection issues**: Verify keys and host URL, or disable Langfuse in initialization

## 📝 License

MIT License - see [LICENSE](LICENSE) file for details

## 🤝 Contributing

Contributions welcome! Please feel free to submit a Pull Request.

## ⚠️ Security Note

Never commit your `.env` file or expose API keys. The `.gitignore` file is configured to exclude sensitive files.
