# Simple Chatbot

A conversational chatbot built with Streamlit and LangChain, powered by Ollama models.

## Features

- Conversational chat interface with message history
- Local processing with Ollama models
- Configurable model settings via YAML

## Prerequisites

- Python 3.13+
- [Ollama](https://ollama.ai/) installed and running
- A model downloaded in Ollama (e.g., `llama3.2:1b`)

## Installation

1. Clone the repository and navigate to the directory

2. Install dependencies:

   ```bash
   uv sync
   ```

3. Download a model in Ollama:
   ```bash
   ollama pull llama3.2:1b
   ```

## Configuration

Edit `config.yaml` to change model settings:

```yaml
model:
  name: "llama3.2:1b"
  provider: "ollama"
  temperature: 0.7
  max_tokens: 1000
```

## Usage

Start the application:

```bash
streamlit run main.py
```

Open your browser to the provided URL and start chatting!

## Project Structure

- `main.py` - Main Streamlit application
- `config.py` - Configuration models
- `config.yaml` - Model settings
- `pyproject.toml` - Dependencies

## Troubleshooting

- **Model not found**: Run `ollama list` to see available models
- **Ollama not running**: Start with `ollama serve`
- **Config errors**: Check that `config.yaml` has all required fields
