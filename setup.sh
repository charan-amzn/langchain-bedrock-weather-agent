#!/bin/bash
set -e

echo "=========================================="
echo "🌤️  Weather AI Agent Setup"
echo "=========================================="
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found"
    exit 1
fi
echo "✅ Python found"
echo ""

# Create venv
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment exists"
fi
echo ""

# Activate and install
source venv/bin/activate
pip install --upgrade pip > /dev/null 2>&1
pip install -r requirements.txt > /dev/null 2>&1
echo "✅ Dependencies installed"
echo ""

# Configure
if [ ! -f ".env" ]; then
    echo "📝 Configuration"
    echo ""
    
    read -p "AWS Region (us-east-1): " aws_region
    aws_region=${aws_region:-us-east-1}
    
    read -p "AWS Access Key: " aws_key
    read -p "AWS Secret Key: " aws_secret
    
    echo ""
    echo "Models: 1) Claude 3 Sonnet  2) Claude 3 Haiku  3) Custom"
    read -p "Select (1): " model_choice
    
    case $model_choice in
        2) model="anthropic.claude-3-haiku-20240307-v1:0" ;;
        3) read -p "Model ID: " model ;;
        *) model="anthropic.claude-3-sonnet-20240229-v1:0" ;;
    esac
    
    echo ""
    read -p "OpenWeatherMap API Key: " weather_key
    
    echo ""
    read -p "Enable Langfuse? (y/n): " enable_lf
    
    if [ "$enable_lf" = "y" ]; then
        read -p "Langfuse Public Key: " lf_pub
        read -p "Langfuse Secret Key: " lf_sec
        read -p "Langfuse Host (https://cloud.langfuse.com): " lf_host
        lf_host=${lf_host:-https://cloud.langfuse.com}
    else
        lf_pub=""
        lf_sec=""
        lf_host="https://cloud.langfuse.com"
    fi
    
    cat > .env <<EOF
AWS_REGION=$aws_region
AWS_ACCESS_KEY_ID=$aws_key
AWS_SECRET_ACCESS_KEY=$aws_secret
BEDROCK_MODEL_ID=$model

WEATHER_API_KEY=$weather_key

LANGFUSE_PUBLIC_KEY=$lf_pub
LANGFUSE_SECRET_KEY=$lf_sec
LANGFUSE_HOST=$lf_host
EOF
    
    echo "✅ Configuration saved"
    echo ""
fi

# Test
echo "🧪 Testing"
echo ""
read -p "Test city (London): " city
city=${city:-London}
echo ""

python <<EOF
import os
from dotenv import load_dotenv
from weather_agent import WeatherAgent

# Load .env from current directory explicitly
env_path = os.path.join(os.getcwd(), '.env')
load_dotenv(dotenv_path=env_path)

print("=" * 60)
print("Testing weather agent with city: $city")
print("=" * 60)
print()

agent = WeatherAgent()
response = agent.chat("What is the weather in $city?")
print(response)

print()
print("=" * 60)
print("✅ Setup Complete!")
print("=" * 60)
print()
print("📊 What just happened:")
print("  • Agent called OpenWeatherMap API to fetch weather data")
print("  • AWS Bedrock (Claude) processed the request")

langfuse_enabled = bool(os.getenv("LANGFUSE_PUBLIC_KEY") and os.getenv("LANGFUSE_SECRET_KEY"))
if langfuse_enabled:
    langfuse_host = os.getenv("LANGFUSE_HOST", "https://cloud.langfuse.com")
    print(f"  • Trace sent to Langfuse for observability")
    print()
    print("🔍 View your trace:")
    print(f"  → Login to: {langfuse_host}")
    print("  → Navigate to 'Traces' to see the full execution")
    print("  → You will see: LLM calls, tool usage, latency, tokens")
else:
    print("  • Langfuse not configured (observability disabled)")

print()
print("🚀 Next steps:")
print("  → Activate virtual environment: source venv/bin/activate")
print("  → Run the agent: python agent.py")
print("  → Try queries like:")
print("     - 'What's the weather in Tokyo?'")
print("     - 'What time is it in New York?'")
print("     - 'Compare weather in Paris and Berlin'")
print()
EOF
