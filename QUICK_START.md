# Quick Start Guide

## First Time Setup

1. **Install dependencies:**
   ```bash
   ./setup.sh
   ```
   This will create a virtual environment, install packages, and configure your API keys.

2. **Or manual setup:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env
   # Edit .env with your API keys
   ```

## Running the Agent

```bash
source venv/bin/activate
python agent.py
```

## Required API Keys

- **AWS Bedrock**: AWS credentials with Bedrock access
- **OpenWeatherMap**: Free API key from https://openweathermap.org/api
- **Langfuse** (optional): Free account at https://langfuse.com

## Example Queries

- "What's the weather in Tokyo?"
- "What time is it in New York?"
- "Compare weather in Paris and Berlin"

For more details, see [README.md](README.md)
