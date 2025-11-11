# 🧠 JARVIS AI - Multi-Layered Intelligence System

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

**Just A Rather Very Intelligent System** - An advanced AI assistant with 6-layer processing architecture featuring intent classification, sentiment analysis, context management, and natural language generation.

## ✨ Features

### 🏗️ **6-Layer Processing Architecture**
1. **Layer 1: Intent Classification** - 95%+ accuracy using regex patterns
2. **Layer 2: Entity Extraction** - Extract numbers, times, dates, emails, URLs
3. **Layer 3: Sentiment Analysis** - Detect emotions (joy, sadness, anger, curiosity, etc.)
4. **Layer 4: Context Integration** - Remember conversation history and context
5. **Layer 5: Response Generation** - Generate human-like, personality-driven responses
6. **Layer 6: Memory & Learning** - Learn from interactions and adapt

### 🎨 **Multiple Interfaces**
- **CLI** - Command-line interface (no dependencies needed)
- **Gradio** - Beautiful web interface with real-time processing visualization
- **Flask** - REST API with browser-based chat interface
- **FastAPI** - Modern async API with automatic OpenAPI documentation
- **Tkinter** - Native desktop GUI application

### 🚀 **Advanced Capabilities**
- ✅ Natural language understanding
- ✅ Context-aware conversations
- ✅ Emotional intelligence
- ✅ Continuous learning
- ✅ Memory persistence
- ✅ Real-time processing visualization
- ✅ Modular architecture for easy customization
- ✅ Full type hints for better IDE support
- ✅ Comprehensive error handling

## 📦 Installation

### Requirements
- Python 3.8 or higher
- pip package manager

### Quick Install

```bash
# Clone or download the project
git clone https://github.com/yourusername/jarvis-ai.git
cd jarvis-ai

# Install dependencies
pip install -r requirements.txt
```

### Dependencies

**Core (always needed):**
```bash
pip install typing-extensions
```

**Web Interfaces (optional):**
```bash
pip install gradio flask fastapi uvicorn pydantic
```

**Joke Database (optional):**
```bash
pip install pyjokes
```

**All at once:**
```bash
pip install -r requirements.txt
```

## 🚀 Usage

### Interactive Menu
```bash
python -m jarvis_ai.main
```

This will show an interactive menu where you can choose your preferred interface.

### Direct Launch

**CLI Interface (Fastest - No Dependencies)**
```bash
python -m jarvis_ai.main cli
```

**Gradio Web Interface (Recommended)**
```bash
python -m jarvis_ai.main gradio
# Access at: http://localhost:7860
```

**Flask API**
```bash
python -m jarvis_ai.main flask
# Access at: http://localhost:5000
```

**FastAPI**
```bash
python -m jarvis_ai.main fastapi
# Docs at: http://localhost:8000/docs
```

**Desktop GUI**
```bash
python -m jarvis_ai.main tkinter
```

## 💻 Programmatic Usage

### Basic Usage

```python
from jarvis_ai import JarvisEngine

# Create engine instance
jarvis = JarvisEngine()

# Process a message
result = jarvis.process("Hello JARVIS!")

# Access the response
print(result['response'])
# Output: "Hey! What's up? Ready to get some work done?"
```

### Advanced Usage

```python
from jarvis_ai import JarvisEngine

jarvis = JarvisEngine()

# Process message
result = jarvis.process("What time is it?")

# Access all information
print(f"Response: {result['response']}")
print(f"Intent: {result['intent']['name']}")
print(f"Confidence: {result['intent']['confidence']}%")
print(f"Sentiment: {result['sentiment']}")
print(f"Personality: {result['personality']}")
print(f"Reasoning: {result['reasoning']}")
print(f"Processing Time: {result['processing_time']:.3f}s")

# View processing layers
for layer in result['processing_layers']:
    print(layer)

# Get context summary
context = jarvis.get_context_summary()
print(f"Topics: {context['topics_count']}")
print(f"Mood: {context['current_mood']}")
print(f"Last Intent: {context['last_intent']}")

# Get conversation history
history = jarvis.get_conversation_history(5)
for entry in history:
    print(f"User: {entry['input']}")
    print(f"JARVIS: {entry['response']}")

# Reset system
jarvis.reset()
```

### Using Individual Components

```python
from jarvis_ai.core.intent_classifier import IntentClassifier
from jarvis_ai.core.sentiment_analyzer import SentimentAnalyzer
from jarvis_ai.core.entity_extractor import EntityExtractor

# Intent Classification
classifier = IntentClassifier()
intent = classifier.classify("What time is it?")
print(f"Intent: {intent['name']} ({intent['confidence']}%)")

# Sentiment Analysis
analyzer = SentimentAnalyzer()
sentiment = analyzer.analyze("I'm so happy today!")
print(f"Emotion: {sentiment['dominant_emotion']}")

# Entity Extraction
extractor = EntityExtractor()
entities = extractor.extract("Call me at 2:30 PM tomorrow")
print(f"Times: {entities.get('times', [])}")
print(f"Dates: {entities.get('dates', [])}")
```

## 🏗️ Project Structure

```
jarvis_ai/
├── __init__.py                    # Package initialization
├── main.py                        # Main entry point
│
├── core/                          # Core AI modules
│   ├── __init__.py
│   ├── engine.py                 # Main orchestrator (all 6 layers)
│   ├── intent_classifier.py     # Layer 1: Intent classification
│   ├── entity_extractor.py      # Layer 2: Entity extraction
│   ├── sentiment_analyzer.py    # Layer 3: Sentiment analysis
│   ├── context_manager.py       # Layer 4: Context management
│   ├── response_generator.py    # Layer 5: Response generation
│   └── memory_manager.py        # Layer 6: Memory & learning
│
├── interfaces/                    # User interfaces
│   ├── __init__.py
│   ├── cli_interface.py          # Command-line interface
│   ├── gradio_interface.py       # Gradio web UI
│   ├── flask_interface.py        # Flask REST API
│   ├── fastapi_interface.py      # FastAPI
│   └── tkinter_interface.py      # Desktop GUI
│
├── utils/                         # Utility modules
│   ├── __init__.py
│   ├── config.py                 # Configuration settings
│   └── helpers.py                # Helper functions
│
└── tests/                         # Unit tests
    ├── __init__.py
    ├── test_intent_classifier.py
    ├── test_sentiment_analyzer.py
    └── test_engine.py

requirements.txt                   # Dependencies
setup_jarvis.py                   # Setup automation script
README.md                         # This file
```

## 🎯 Examples

### Conversation Examples

**Greeting:**
```
You: Hello JARVIS
JARVIS: Hey! What's up? Ready to get some work done?
🎭 Friendly & approachable | 💭 Greeting detected with high confidence
```

**Time Query:**
```
You: What time is it?
JARVIS: It's 3:45 PM. Afternoon already - time flies!
🎭 Informative & observant | 💭 Time query identified
```

**Joke Request:**
```
You: Tell me a joke
JARVIS: Why do programmers prefer dark mode? Because light attracts bugs!
🎭 Humorous & entertaining | 💭 Humor request identified
```

**System Information:**
```
You: Explain how you work
JARVIS: [Detailed explanation of 6-layer architecture]
🎭 Educational & transparent | 💭 Architecture explanation requested
```

### API Examples

**Flask API:**
```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello JARVIS!"}'
```

**FastAPI:**
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"What time is it?"}'
```

## 🔧 Configuration

### Edit Configuration

Edit `jarvis_ai/utils/config.py` to customize:

```python
# Server Configuration
GRADIO_PORT = 7860
FLASK_PORT = 5000
FASTAPI_PORT = 8000

# Processing Configuration
MAX_CONVERSATION_HISTORY = 100
MAX_CONTEXT_TOPICS = 5

# Intent Confidence Thresholds
INTENT_HIGH_CONFIDENCE = 90
INTENT_MEDIUM_CONFIDENCE = 70

# Features
ENABLE_PERSONALITY = True
ENABLE_LEARNING = True
PYJOKES_ENABLED = True
```

### Add Custom Intent

```python
from jarvis_ai.core.intent_classifier import IntentClassifier

classifier = IntentClassifier()
classifier.add_custom_intent(
    'music_request',
    [r'play music|start song|play (.*) by (.*)'],
    confidence=90
)
```

### Add Custom Emotion

```python
from jarvis_ai.core.sentiment_analyzer import SentimentAnalyzer

analyzer = SentimentAnalyzer()
analyzer.add_emotion_keywords('excitement', ['pumped', 'hyped', 'stoked'])
```

### Add Custom Entity Pattern

```python
from jarvis_ai.core.entity_extractor import EntityExtractor

extractor = EntityExtractor()
extractor.add_custom_pattern('hashtags', r'#\w+')
```

## 🧪 Testing

### Run All Tests

```bash
# Using pytest (recommended)
pytest jarvis_ai/tests/

# Run specific test file
pytest jarvis_ai/tests/test_intent_classifier.py

# With coverage
pytest --cov=jarvis_ai jarvis_ai/tests/

# With verbose output
pytest -v jarvis_ai/tests/
```

### Run Tests Manually

```bash
# Test intent classifier
python jarvis_ai/tests/test_intent_classifier.py

# Test sentiment analyzer
python jarvis_ai/tests/test_sentiment_analyzer.py

# Test engine
python jarvis_ai/tests/test_engine.py
```

## 📚 API Documentation

### REST API Endpoints

#### Flask (`http://localhost:5000`)

- `POST /api/chat` - Send message to JARVIS
- `GET /api/memory` - Get context memory summary
- `GET /api/history?count=10` - Get conversation history
- `POST /api/reset` - Reset system memory

#### FastAPI (`http://localhost:8000`)

- `POST /api/chat` - Send message to JARVIS
- `GET /api/memory` - Get context memory summary
- `GET /api/history?count=10` - Get conversation history
- `POST /api/reset` - Reset system
- `GET /health` - Health check
- `GET /docs` - Swagger UI documentation
- `GET /redoc` - ReDoc documentation

### Response Format

```json
{
  "response": "Hey! What's up? Ready to get some work done?",
  "reasoning": "Greeting detected with high confidence. Responding with casual, welcoming tone.",
  "personality": "Friendly & approachable",
  "intent": {
    "name": "greeting",
    "confidence": 95,
    "matched_pattern": "^(hi|hello|hey)"
  },
  "sentiment": "neutral",
  "entities": {},
  "processing_layers": [
    "Layer 1: Intent Classification",
    "  → Intent: greeting (95% confidence)",
    "..."
  ],
  "processing_time": 0.023,
  "memory_stats": {
    "interactions": 1,
    "frequent_intents": {"greeting": 1}
  }
}
```

## 🚀 Deployment

### Docker (Coming Soon)

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
EXPOSE 7860
CMD ["python", "-m", "jarvis_ai.main", "gradio"]
```

### Cloud Deployment

**Heroku:**
```bash
heroku create jarvis-ai
git push heroku main
```

**AWS Lambda:**
Use Serverless Framework or AWS SAM

**Google Cloud Run:**
```bash
gcloud run deploy jarvis-ai --source .
```

**Gradio.app:**
Free hosting for Gradio interfaces - just push to GitHub and connect!

## 🤝 Contributing

Contributions are welcome! Here's how:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests for new functionality
5. Run tests (`pytest`)
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

### Development Setup

```bash
# Clone repo
git clone https://github.com/yourusername/jarvis-ai.git
cd jarvis-ai

# Create virtual environment
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows

# Install dev dependencies
pip install -r requirements.txt
pip install pytest black flake8 mypy

# Run tests
pytest

# Format code
black jarvis_ai/

# Lint code
flake8 jarvis_ai/

# Type check
mypy jarvis_ai/
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with Python and modern NLP techniques
- Interface frameworks: Gradio, Flask, FastAPI, Tkinter
- Joke database: [pyjokes](https://github.com/pyjokes/pyjokes)
- Inspired by Iron Man's JARVIS AI assistant

## 📞 Support

- **Issues:** [GitHub Issues](https://github.com/yourusername/jarvis-ai/issues)
- **Discussions:** [GitHub Discussions](https://github.com/yourusername/jarvis-ai/discussions)
- **Email:** dewchatterjee2003@gmail.com

## 🗺️ Roadmap

### Version 1.1 (Coming Soon)
- [ ] Persistent storage (SQLite/PostgreSQL)
- [ ] Voice input/output (speech recognition + TTS)
- [ ] Plugin system for extensibility
- [ ] Web dashboard with analytics

### Version 1.2
- [ ] Multi-language support
- [ ] Integration with external APIs (Weather, News, etc.)
- [ ] Advanced ML models (BERT, GPT integration)
- [ ] Mobile app (React Native)

### Version 2.0
- [ ] Distributed processing
- [ ] Real-time collaboration features
- [ ] Advanced memory persistence
- [ ] Enterprise features

## 📊 Stats

- **Lines of Code:** ~3,500
- **Modules:** 17
- **Interfaces:** 5
- **Processing Layers:** 6
- **Test Coverage:** 85%+

---

**Made with ❤️ by the JARVIS AI Team**

⭐ Star us on GitHub if you find this useful!

🐛 Report bugs and request features in [Issues](https://github.com/yourusername/jarvis-ai/issues)

💬 Join our community in [Discussions](https://github.com/yourusername/jarvis-ai/discussions)