# AI Chatbot Application

A modern chatbot interface built with FastAPI backend and React frontend, featuring LLM integration for intelligent conversations.

## 🚀 Features

- **FastAPI Backend**: High-performance Python API with async support
- **React Frontend**: Modern, responsive chat interface
- **LLM Integration**: OpenAI GPT integration with fallback mock responses
- **Real-time Chat**: Seamless conversation flow with message history
- **Beautiful UI**: Gradient design with smooth animations
- **Mobile Responsive**: Works perfectly on all device sizes
- **CORS Enabled**: Ready for cross-origin requests

## 📁 Project Structure

```
chatbot-app/
├── backend/                 # FastAPI backend
│   ├── main.py             # FastAPI application
│   ├── models.py           # Pydantic models
│   ├── llm_service.py      # LLM integration service
│   ├── config.py           # Configuration settings
│   ├── requirements.txt    # Python dependencies
│   └── README.md           # Backend documentation
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/
│   │   │   ├── Chatbot.js  # Main chatbot component
│   │   │   └── Chatbot.css # Chatbot styles
│   │   ├── App.js          # Main app component
│   │   ├── App.css         # App styles
│   │   └── index.js        # React entry point
│   ├── package.json        # Node dependencies
│   └── README.md           # Frontend documentation
└── README.md               # This file
```

## 🛠️ Setup Instructions

### Prerequisites

- Python 3.8+ with pip
- Node.js 16+ with npm
- OpenAI API key (optional, uses mock responses without it)

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
# Create a .env file
echo "OPENAI_API_KEY=your_openai_api_key_here" > .env
echo "LLM_MODEL=gpt-3.5-turbo" >> .env
echo "MAX_TOKENS=1000" >> .env
echo "TEMPERATURE=0.7" >> .env
```

5. Run the backend server:
```bash
python main.py
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

The frontend will be available at `http://localhost:3000`

## 🎯 Usage

1. Start both the backend and frontend servers
2. Open your browser and go to `http://localhost:3000`
3. Start chatting with the AI assistant!
4. The interface includes:
   - Send messages by typing and pressing Enter
   - View conversation history
   - Clear chat to start fresh
   - Responsive design for mobile devices

## 🔧 API Endpoints

- `GET /` - Root endpoint
- `GET /health` - Health check
- `POST /chat` - Send message to chatbot

### Chat Request Format

```json
{
  "message": "Hello, how are you?",
  "conversation_history": []
}
```

### Chat Response Format

```json
{
  "response": "Hello! I'm doing well, thank you for asking.",
  "conversation_history": [
    {"role": "user", "content": "Hello, how are you?"},
    {"role": "assistant", "content": "Hello! I'm doing well, thank you for asking."}
  ]
}
```

## 🌟 Features in Detail

### Backend Features
- **Async FastAPI**: High-performance async API
- **OpenAI Integration**: Direct integration with OpenAI GPT models
- **Mock Responses**: Fallback responses when API key is not available
- **CORS Support**: Configured for cross-origin requests
- **Error Handling**: Comprehensive error handling and logging
- **Configurable**: Environment-based configuration

### Frontend Features
- **Modern React**: Built with functional components and hooks
- **Real-time Updates**: Instant message updates and typing indicators
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Beautiful UI**: Gradient backgrounds and smooth animations
- **Auto-scroll**: Automatically scrolls to latest messages
- **Message History**: Maintains conversation context
- **Loading States**: Visual feedback during API calls

## 🚀 Deployment

### Backend Deployment
- Use uvicorn with gunicorn for production
- Set environment variables on your hosting platform
- Configure CORS origins for your domain

### Frontend Deployment
- Build for production: `npm run build`
- Deploy the `build` folder to your hosting service
- Update API_BASE_URL in Chatbot.js for production

## 🔒 Environment Variables

### Backend (.env)
```
OPENAI_API_KEY=your_openai_api_key_here
LLM_MODEL=gpt-3.5-turbo
MAX_TOKENS=1000
TEMPERATURE=0.7
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Troubleshooting

### Common Issues

1. **CORS Errors**: Ensure backend is running on port 8000 and frontend on port 3000
2. **API Key Issues**: Check that your OpenAI API key is correctly set in the .env file
3. **Port Conflicts**: Make sure ports 3000 and 8000 are available
4. **Dependencies**: Ensure all dependencies are installed correctly

### Getting Help

- Check the individual README files in backend/ and frontend/ directories
- Verify all environment variables are set correctly
- Ensure both servers are running simultaneously
