# Contributing to Weather AI Agent

Thanks for your interest in contributing! Here are some guidelines to help you get started.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone <your-fork-url>`
3. Create a branch: `git checkout -b feature/your-feature-name`
4. Make your changes
5. Test your changes thoroughly
6. Commit with clear messages: `git commit -m "Add: feature description"`
7. Push to your fork: `git push origin feature/your-feature-name`
8. Open a Pull Request

## Development Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Add your test API keys to .env
```

## Code Style

- Follow PEP 8 guidelines
- Use type hints where appropriate
- Add docstrings for functions and classes
- Keep functions focused and concise

## Testing

Before submitting a PR:
- Test the agent with various queries
- Verify all tools work correctly
- Check that memory/reset functionality works
- Ensure no API keys are committed

## Pull Request Guidelines

- Provide a clear description of changes
- Reference any related issues
- Include examples of new functionality
- Update README.md if adding features
- Ensure .gitignore excludes sensitive files

## Adding New Tools

When adding tools to `tools.py`:
1. Create a clear, focused function
2. Add proper error handling
3. Write a descriptive tool description for the agent
4. Test with the agent to ensure it uses the tool correctly
5. Update README.md with usage examples

## Questions?

Open an issue for discussion before starting major changes.
