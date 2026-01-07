# SmartMeet: AI-Powered Meeting Summarizer

![SmartMeet Banner](https://img.shields.io/badge/SmartMeet-AI%20Powered-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.8+-green?style=flat-square)
![React](https://img.shields.io/badge/React-18.2-blue?style=flat-square)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-teal?style=flat-square)

SmartMeet is a web-based application that automates meeting summarization by extracting key points, decisions, and action items using state-of-the-art Natural Language Processing (NLP) techniques. Turn hours of meeting recordings into concise, actionable summaries in minutes.

## ✨ Features

- **🎤 AI Transcription**: Automatic speech-to-text conversion using OpenAI Whisper
- **🧠 Smart Summarization**: Extract key points, action items, and decisions using BART/T5 transformers
- **👥 Speaker Diarization**: Identify and separate different speakers (pyannote.audio)
- **📄 Multi-Format Export**: Download summaries as PDF, DOCX, Markdown, or TXT
- **🎨 Premium UI**: Modern, responsive dark theme interface built with React and Tailwind CSS
- **⚡ Real-time Processing**: Fast audio processing with progress tracking
- **🌐 Cross-Platform**: Works on Windows, macOS, and Linux

## 🏗️ Architecture

```
SmartMeet/
├── backend/                 # Python FastAPI backend
│   ├── main.py             # FastAPI application
│   ├── models/             # Pydantic schemas
│   ├── services/           # AI services (transcription, summarization, export)
│   └── requirements.txt    # Python dependencies
│
└── frontend/               # React frontend
    ├── src/
    │   ├── components/     # React components
    │   ├── pages/          # Page components
    │   ├── services/       # API service
    │   └── index.css       # Tailwind styles
    └── package.json        # Node dependencies
```

## 🚀 Getting Started

### Prerequisites

- **Python 3.8+**
- **Node.js 16+** and npm
- **Git**
- **8GB+ RAM** (16GB recommended for AI models)
- **GPU** (optional, but recommended for faster processing)

### Backend Setup

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment** (optional):
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

5. **Run the backend server**:
   ```bash
   python main.py
   ```

   The API will be available at `http://localhost:8000`
   
   API Documentation: `http://localhost:8000/docs`

### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Run development server**:
   ```bash
   npm run dev
   ```

   The app will be available at `http://localhost:5173`

## 📖 Usage

1. **Open the application** in your browser at `http://localhost:5173`

2. **Navigate to the App page** by clicking "Get started" or "App" in the navigation

3. **Upload an audio file**:
   - Drag and drop your meeting recording
   - Or click "Select File" to browse
   - Supported formats: MP3, WAV, M4A, OGG, FLAC, WebM, MP4

4. **Wait for processing**:
   - Audio transcription (30-60 seconds for a 10-minute meeting)
   - Summary generation (10-20 seconds)

5. **Review the results**:
   - View full transcript with timestamps
   - Read structured summary with key points, action items, and decisions
   - See identified participants

6. **Export your summary**:
   - Copy to clipboard
   - Download as TXT, Markdown, or PDF

## 🔧 Configuration

### Backend Configuration (.env)

```env
# HuggingFace API Token (optional, for speaker diarization)
HUGGINGFACE_TOKEN=your_token_here

# Server Configuration
HOST=0.0.0.0
PORT=8000

# CORS Origins
CORS_ORIGINS=http://localhost:5173,http://localhost:3000

# Model Configuration
WHISPER_MODEL=base  # Options: tiny, base, small, medium, large
SUMMARIZATION_MODEL=facebook/bart-large-cnn
```

### Model Selection

**Whisper Models** (speech-to-text):
- `tiny`: Fastest, lowest accuracy (~1GB RAM)
- `base`: Good balance (~1GB RAM) - **Default**
- `small`: Better accuracy (~2GB RAM)
- `medium`: High accuracy (~5GB RAM)
- `large`: Best accuracy (~10GB RAM)

**Summarization Models**:
- `facebook/bart-large-cnn`: High quality, general purpose - **Default**
- `sshleifer/distilbart-cnn-12-6`: Faster, smaller model
- `google/pegasus-xsum`: Abstractive summarization
- `t5-base`: Versatile text-to-text model

## 📊 API Endpoints

### Upload Audio
```http
POST /upload-audio
Content-Type: multipart/form-data

file: <audio_file>
```

### Process Audio
```http
POST /process-audio?filename=<filename>
```

### Export Summary
```http
GET /export/{format}?filename=<filename>&meeting_title=<title>

Formats: pdf, docx, markdown, txt
```

### Cleanup
```http
DELETE /cleanup/{filename}
```

## 🎨 Tech Stack

### Backend
- **FastAPI**: Modern Python web framework
- **OpenAI Whisper**: Speech recognition
- **HuggingFace Transformers**: Text summarization
- **pyannote.audio**: Speaker diarization
- **ReportLab**: PDF generation
- **python-docx**: DOCX generation

### Frontend
- **React 18**: UI library
- **Tailwind CSS**: Utility-first CSS framework
- **React Router**: Client-side routing
- **Axios**: HTTP client
- **Vite**: Build tool and dev server

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is part of an academic submission for Bachelor of Engineering in Computer Science & Engineering (AI & ML) at P. Shah Institute of Technology, Thane.

## 👥 Team

- Sanket Kudale (22106059)
- Ranjit Kadam (22106034)
- Tejas Kalokhe (22106049)
- Sahil Govardhane (22106097)

**Guide**: Prof. Sayali P. Badhan

## 🙏 Acknowledgments

- OpenAI for Whisper model
- HuggingFace for transformer models
- FastAPI and React communities

## 📞 Support

For issues and questions, please open an issue on the GitHub repository.

---

**Made with ❤️ by the SmartMeet Team**
