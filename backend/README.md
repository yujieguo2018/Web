# Chatbot Backend

This is the FastAPI backend for the chatbot application.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables:
```bash
# Create a .env file with your OpenAI API key
OPENAI_API_KEY=your_openai_api_key_here
LLM_MODEL=gpt-3.5-turbo
MAX_TOKENS=1000
TEMPERATURE=0.7
```

3. Run the server:
```bash
python main.py
```

The API will be available at `http://localhost:8000`

## API Endpoints

- `GET /` - Root endpoint
- `GET /health` - Health check
- `POST /chat` - Send a message to the chatbot

## Chat Endpoint

Send a POST request to `/chat` with the following JSON structure:

```json
{
  "message": "Hello, how are you?",
  "conversation_history": []
}
```

The response will include the AI's response and updated conversation history.
