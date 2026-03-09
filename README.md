# LiveKit Agents

A Python-based project that implements AI agents using LiveKit for real-time communication and interaction. This project leverages OpenAI models (such as GPT-4o) for natural language processing and conversation capabilities.

## Features

- Integration with LiveKit for real-time communication
- AI-powered conversation agents using OpenAI models (e.g., GPT-4o)
- Modular architecture for easy extension and customization
- Environment-based configuration management

## Prerequisites

- Python 3.8 or higher
- LiveKit server instance
- OpenAI API access (for GPT-4o and related models)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/livekit-agents.git
cd livekit-agents
```

2. Create and activate a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows, use `.venv\Scripts\activate`
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Project Structure

```
livekit-agents/
├── agents/           # AI agent implementations
├── KMS/             # Key Management System
├── prompts/         # AI prompt templates
├── utils/           # Utility functions
├── requirements.txt # Project dependencies
└── .env            # Environment configuration (create this)
```

## Configuration

Create a `.env` file in the root directory with the following variables:

```env
LIVEKIT_API_KEY=your_livekit_api_key
LIVEKIT_API_SECRET=your_livekit_api_secret
LIVEKIT_HOST=your_livekit_host
OPENAI_API_KEY=your_openai_api_key
GOOGLE_API_KEY=your_google_api_key
```

## Usage

The main agent implementation is in `agents/immytalk.py`. This agent can be used to create interactive conversations using OpenAI models (such as GPT-4o).

## Dependencies

- python-dotenv: Environment variable management
- aiohttp: Asynchronous HTTP client/server
- livekit-agents: LiveKit agent framework
- livekit-plugins: LiveKit plugin system
- openai: OpenAI Python SDK (for GPT-4o and related models)
- typing-extensions: Enhanced type hints
- logging: Logging functionality
- pathlib: Object-oriented filesystem paths

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- LiveKit team for the real-time communication framework
python ./agents/immytalk.py dev
- OpenAI for the GPT-4o and related models
