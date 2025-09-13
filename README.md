# AutoGen FastAPI Chat Application

A FastAPI-based web application that integrates with AutoGen to provide an interactive chat interface with AI agents.

## Features

- Interactive web-based chat interface
- Integration with Azure OpenAI's GPT-4 model
- Conversation history tracking using Redis
- RESTful API endpoints for chat functionality
- CORS-enabled for frontend-backend communication

## Prerequisites

- Python 3.13 or higher
- Redis server
- Azure OpenAI API credentials
- GitHub token with access to the model endpoint

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/tienloinguyen22/autogen-fastapi.git
   cd autogen-fastapi
   ```

2. Create and activate a virtual environment:
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\\Scripts\\activate
   ```

3. Install dependencies using `uv`:
   ```bash
   # Install uv if you haven't already
   curl -sSf https://astral.sh/uv/install.sh | sh

   # Install dependencies
   uv pip install -e .
   ```

## Configuration

1. Set up your environment variables in a `.env` file:
   ```
   PERSONAL_GITHUB_TOKEN=your_github_token
   ```

2. Ensure Redis server is running locally on the default port (6379) or update the Redis connection in [app_agent.py](cci:7://file:///Users/tienloinguyen/Desktop/autogen-fastapi/app_agent.py:0:0-0:0).

## Running the Application

1. Start the FastAPI server:
   ```bash
   uvicorn app_agent:app --reload --port 8001
   ```

2. Open your browser and navigate to:
   ```
   http://localhost:8001
   ```

## Project Structure

- [app_agent.py](cci:7://file:///Users/tienloinguyen/Desktop/autogen-fastapi/app_agent.py:0:0-0:0): Main FastAPI application with chat endpoints
- [html/](cci:7://file:///Users/tienloinguyen/Desktop/autogen-fastapi/html/app_agent.html:0:0-0:0): Frontend static files
  - [app_agent.html](cci:7://file:///Users/tienloinguyen/Desktop/autogen-fastapi/html/app_agent.html:0:0-0:0): Chat interface
- [pyproject.toml](cci:7://file:///Users/tienloinguyen/Desktop/autogen-fastapi/pyproject.toml:0:0-0:0): Project dependencies and metadata
- [docker-compose.yml](cci:7://file:///Users/tienloinguyen/Desktop/autogen-fastapi/docker-compose.yml:0:0-0:0): Docker configuration (currently minimal)

## API Endpoints

- `GET /`: Serves the chat interface
- `GET /histories`: Retrieves chat history
- `POST /chat`: Handles chat messages

## Dependencies

- FastAPI: Web framework
- AutoGen: For AI agent functionality
- Redis: For conversation history storage
- Uvicorn: ASGI server
- Azure AI: For model inference

### Testing

Run the test suite (when available):
```bash
pytest
```
