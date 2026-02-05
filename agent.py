import os
import sys

# Check if running in virtual environment
try:
    from dotenv import load_dotenv
except ImportError:
    print("❌ Error: Dependencies not found")
    print()
    print("Please activate the virtual environment first:")
    print("  → source venv/bin/activate")
    print()
    print("Then run the agent:")
    print("  → python agent.py")
    print()
    sys.exit(1)

from weather_agent import WeatherAgent

# Load environment variables
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))

def main():
    print("=" * 60)
    print("🌤️  Weather AI Agent")
    print("=" * 60)
    print()
    
    print("Initializing...")
    try:
        agent = WeatherAgent(enable_langfuse=True)
        print("✅ Ready!\n")
        
        # Check if Langfuse is configured
        langfuse_enabled = bool(os.getenv("LANGFUSE_PUBLIC_KEY") and os.getenv("LANGFUSE_SECRET_KEY"))
        if langfuse_enabled:
            langfuse_host = os.getenv("LANGFUSE_HOST", "https://cloud.langfuse.com")
            print(f"📊 Langfuse observability enabled")
            print(f"   View traces at: {langfuse_host}")
            print()
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return
    
    print("Ask about weather, time, or dates")
    print("Commands: 'quit', 'exit', 'reset'")
    print("=" * 60)
    print()
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ['quit', 'exit']:
                print("\n👋 Goodbye!")
                break
            
            if user_input.lower() == 'reset':
                agent.reset_memory()
                print("🔄 Memory cleared\n")
                continue
            
            print()
            response = agent.chat(user_input)
            print(f"\nAgent: {response}\n")
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}\n")


if __name__ == "__main__":
    main()
