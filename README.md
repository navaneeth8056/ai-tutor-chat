# Fika Tutor - AI-Powered Learning Assistant

An intelligent tutoring system that helps you learn from PDF documents through interactive conversations. Upload a PDF, explore topics, and ask questions to get personalized explanations.

## Features

- 📄 **PDF Processing**: Upload and extract text from PDF documents
- 🎯 **Topic Extraction**: Automatically identifies main topics and subtopics from your document
- 💬 **Interactive Chat**: Ask questions about specific topics and get AI-powered answers
- 📚 **Document-Based Learning**: Answers are sourced from your document when available, with fallback to general knowledge
- 🎨 **Modern UI**: Clean and intuitive interface for seamless learning experience

## Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: HTML, CSS, JavaScript
- **AI**: OpenAI GPT-4o-mini
- **PDF Processing**: pdfplumber

## Setup Instructions

### Prerequisites

- Python 3.11 or higher
- OpenAI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd "Fika Tutor"
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**
   - Create a `.env` file in the root directory
   - Add your OpenAI API key:
     ```
     OPENAI_API_KEY=your_api_key_here
     ```

6. **Run the application**
   ```bash
   uvicorn main:app --reload
   ```

7. **Open your browser**
   - Navigate to `http://localhost:8000`

## Usage

1. **Upload a PDF**: Click "Choose File" and select a PDF document, then click "Upload PDF"
2. **Select a Topic**: Click on any topic card to start learning about it
3. **Read the Summary**: A summary of the topic will appear automatically
4. **Ask Questions**: Type your questions in the chat input and press Enter or click "Ask"

## Project Structure

```
Fika Tutor/
├── main.py                 # FastAPI application entry point
├── config.py              # Configuration and environment variables
├── pdf_processor.py       # PDF text extraction
├── chunker.py            # Document chunking logic
├── topic_extractor.py    # Topic extraction using AI
├── topic_mapper.py       # Maps topics to relevant chunks
├── summary_generator.py   # Generates topic summaries
├── chat_engine.py        # Handles Q&A functionality
├── frontend/
│   ├── index.html        # Main UI
│   ├── style.css         # Styling
│   └── script.js         # Frontend logic
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## API Endpoints

- `GET /` - Serves the main UI
- `POST /upload-pdf` - Uploads and processes a PDF file
- `POST /summary` - Generates a summary for a selected topic
- `POST /chat` - Handles chat questions and returns answers

## Notes

- Make sure your `.env` file is not committed to version control (it's already in `.gitignore`)
- The application uses OpenAI's GPT-4o-mini model for AI features
- PDF processing supports standard PDF formats

## License

This project is open source and available for educational purposes.

