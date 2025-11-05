# 🤖 AI ChatBot with Image & PDF Analysis

A sophisticated AI-powered chatbot application built with OpenAI's GPT models, featuring a modern web-based GUI and support for image and PDF document analysis.

---

## 📋 Table of Contents
- [Features](#-features)
- [Project Structure](#-project-structure)
- [Prerequisites](#-prerequisites)
- [Installation & Setup](#-installation--setup)
- [Usage Instructions](#-usage-instructions)
- [Technical Details](#-technical-details)
- [API Key Setup](#-api-key-setup)
- [Troubleshooting](#-troubleshooting)
- [Project Architecture](#-project-architecture)
- [Dependencies](#-dependencies)

---

## ✨ Features

### Core Capabilities
- ✅ **Text Conversations**: Natural language chat powered by GPT-4
- ✅ **Image Analysis**: Upload and analyze images using GPT-4 Vision (GPT-4o)
- ✅ **PDF Processing**: Extract and analyze text from PDF documents
- ✅ **Conversation Memory**: Maintains context throughout the chat session
- ✅ **Modern Web GUI**: Beautiful, responsive interface using Flask
- ✅ **Terminal Interface**: Command-line option for quick interactions

### GUI Features
- 🎨 Modern gradient design with smooth animations
- 📎 Drag-and-drop file upload support
- 🖼️ Image preview before sending
- 💬 Chat bubbles with user/bot distinction
- ⌨️ Keyboard shortcuts (Enter to send, Shift+Enter for new line)
- 📱 Responsive design (works on mobile devices)
- 🔄 Auto-resizing input textarea
- ⚡ Real-time typing indicators

---

## 📁 Project Structure

```
Chatbot-Using-OpenAI-API/
│
├── Code/                          # Main application code
│   ├── BotDefinition.py          # Core chatbot logic and AI integration
│   ├── ChatBot.py                # Terminal-based interface
│   ├── GuiChatBot.py             # Flask web application
│   ├── templates/                # HTML templates for web GUI
│   │   └── index.html            # Main chat interface
│   └── uploads/                  # Temporary storage for uploaded files
│
├── .env                          # Environment variables (API keys) - NOT committed
├── .env.example                  # Template for environment variables
├── requirements.txt              # Python dependencies
├── README.md                     # This file - Project documentation
├── SETUP_GUIDE.md               # Detailed setup instructions
├── FILE_UPLOAD_GUIDE.md         # Guide for file upload features
└── .gitignore                   # Git ignore rules
```

---

## 🔧 Prerequisites

Before running this project, ensure you have:

1. **Python 3.8 or higher**
   - Check version: `python --version`
   - Download from: https://www.python.org/downloads/

2. **pip (Python Package Manager)**
   - Usually comes with Python
   - Check version: `pip --version`

3. **OpenAI API Key**
   - Sign up at: https://platform.openai.com/
   - Generate API key at: https://platform.openai.com/api-keys
   - **Note**: Requires active OpenAI account with billing enabled

4. **Internet Connection**
   - Required for API calls to OpenAI

---

## 🚀 Installation & Setup

### Step 1: Extract the Project

```bash
# Extract the ZIP file to your desired location
# Navigate to the project directory
cd Chatbot-Using-OpenAI-API
```

### Step 2: Install Required Dependencies

```bash
# Install all required Python packages
pip install -r requirements.txt
```

**Dependencies installed:**
- `openai` - OpenAI API client library
- `flask` - Web framework for GUI
- `python-dotenv` - Environment variable management
- `PyPDF2` - PDF text extraction
- `Pillow` - Image processing

### Step 3: Configure API Key

1. **Locate the `.env` file in the project root**

2. **Edit the `.env` file:**
   - Open `.env` in any text editor
   - Replace `your-api-key-here` with your actual OpenAI API key
   
   ```
   OPENAI_API_KEY=sk-proj-your-actual-api-key-here
   ```

3. **Save the file**

**⚠️ Security Warning:** Never share your `.env` file with anyone!

---

## 📖 Usage Instructions

### Option 1: Web-Based GUI (Recommended)

1. **Start the web server:**
   ```bash
   cd Code
   python GuiChatBot.py
   ```

2. **Open your browser:**
   - Navigate to: `http://127.0.0.1:5000`

3. **Start chatting:**
   - Type your message in the input box
   - Press Enter to send (or click the send button)
   - Use Shift+Enter for new lines

4. **Upload files (optional):**
   - Click the 📎 paperclip icon
   - Select an image (JPG, PNG, GIF, WEBP) or PDF file
   - Type your question about the file
   - Press Send

5. **Stop the server:**
   - Press `Ctrl+C` in the terminal

### Option 2: Terminal Interface

1. **Run the terminal chatbot:**
   ```bash
   cd Code
   python ChatBot.py
   ```

2. **Interact with the bot:**
   - Type your message and press Enter
   - The AI response will appear below
   - Type `End Chat` to exit

**Note:** Terminal version does not support image/PDF uploads.

---

## 🔬 Technical Details

### Supported File Types

| Type | Extensions | Max Size | Processing Method |
|------|-----------|----------|-------------------|
| Images | .jpg, .jpeg, .png, .gif, .webp | 20 MB | GPT-4 Vision (base64 encoding) |
| Documents | .pdf | 20 MB | Text extraction (PyPDF2) |

### AI Models Used

- **Text Chat**: GPT-4 (configurable to GPT-3.5-turbo)
- **Image Analysis**: GPT-4o (GPT-4 with vision capabilities)
- **PDF Analysis**: GPT-4 (text-based)

### Architecture

```
User Input → Flask Web Server → OpenAIBot Class → OpenAI API → Response
     ↓                               ↓
File Upload → Image/PDF Processing → Multimodal API Call
```

---

## 🔑 API Key Setup

### Getting Your OpenAI API Key

1. **Create an OpenAI Account:**
   - Visit: https://platform.openai.com/signup

2. **Add Billing Information:**
   - Go to: https://platform.openai.com/account/billing
   - Add payment method and credits

3. **Generate API Key:**
   - Navigate to: https://platform.openai.com/api-keys
   - Click "Create new secret key"
   - **Copy the key immediately** (shown only once)

4. **Add to `.env` File:**
   ```
   OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx
   ```

### API Cost Estimates

| Operation | Model | Approximate Cost |
|-----------|-------|------------------|
| Text message | GPT-4 | $0.03 per 1K tokens |
| Image analysis | GPT-4o | $0.01 per image |
| PDF processing | GPT-4 | $0.03 per 1K tokens |

**Note:** Costs are approximate. Check https://openai.com/pricing for current rates.

---

## 🐛 Troubleshooting

### Common Issues and Solutions

#### 1. "OPENAI_API_KEY environment variable is not set"
**Solution:**
- Ensure `.env` file exists in the project root
- Verify the file contains: `OPENAI_API_KEY=your-key-here`
- Check for typos in the key

#### 2. "Error code: 401 - Incorrect API key"
**Solution:**
- Verify your API key is correct
- Generate a new API key from OpenAI dashboard
- Ensure no extra spaces in `.env` file

#### 3. "Module not found" errors
**Solution:**
```bash
pip install -r requirements.txt
```

#### 4. "Could not extract text from PDF"
**Solution:**
- PDF might be image-based (scanned)
- Try a text-based PDF
- Or convert PDF pages to images and upload as images

#### 5. Port 5000 already in use
**Solution:**
- Stop other applications using port 5000
- Or change the port in `GuiChatBot.py`:
```python
app.run(debug=True, port=5001)
```

#### 6. Image upload not working
**Solution:**
- Check file size (must be < 20 MB)
- Verify file format (JPG, PNG, GIF, WEBP only)
- Ensure sufficient API credits for vision model

---

## 🏗️ Project Architecture

### Core Components

#### 1. **BotDefinition.py**
- Contains the `OpenAIBot` class
- Handles all AI interactions
- Manages conversation history
- Processes images and PDFs

**Key Methods:**
- `generate_response()` - Main method for generating AI responses
- `extract_text_from_pdf()` - PDF text extraction
- `encode_image_to_base64()` - Image encoding for vision API

#### 2. **GuiChatBot.py**
- Flask web application
- Routes for serving GUI and handling chat
- File upload management
- Error handling

**Routes:**
- `/` - Serves the chat interface
- `/chat` - Processes messages and files

#### 3. **ChatBot.py**
- Terminal-based interface
- Simple input/output loop
- Good for testing and CLI usage

#### 4. **index.html**
- Modern, responsive chat UI
- JavaScript for real-time interactions
- File upload handling
- Smooth animations

### Data Flow

1. **User Input** → Web form or terminal
2. **File Processing** (if applicable) → Base64 encoding or text extraction
3. **API Request** → OpenAI GPT models
4. **Response Processing** → Extract and format AI response
5. **Display** → Show in GUI or terminal

---

## 📦 Dependencies

```
openai>=1.0.0          # OpenAI API client
flask>=3.0.0           # Web framework
python-dotenv>=1.0.0   # Environment variable management
PyPDF2>=3.0.0          # PDF processing
Pillow>=10.0.0         # Image processing
```

All dependencies are listed in `requirements.txt` and can be installed with:
```bash
pip install -r requirements.txt
```

---

## 📝 Code Quality

### Code Documentation
- ✅ Comprehensive docstrings for all classes and methods
- ✅ Inline comments explaining complex logic
- ✅ Clear variable and function names
- ✅ Well-structured and organized code

### Code Structure
- ✅ Modular design with separation of concerns
- ✅ Reusable components
- ✅ Error handling throughout
- ✅ Security best practices (file validation, secure filenames)

---

## 🔒 Security Features

1. **API Key Protection**
   - Stored in `.env` file (not committed to Git)
   - Loaded using `python-dotenv`

2. **File Upload Security**
   - Extension validation
   - Secure filename sanitization
   - File size limits
   - No execution of uploaded files

3. **Input Validation**
   - Form data validation
   - Error handling for malformed requests

---

## 🎓 Educational Value

This project demonstrates:
- REST API integration (OpenAI API)
- Web development with Flask
- File handling in Python
- Modern frontend development
- Environment variable management
- Secure coding practices
- Modular code architecture

---

## 📞 Support & Documentation

### Additional Guides
- **SETUP_GUIDE.md** - Detailed setup instructions
- **FILE_UPLOAD_GUIDE.md** - File upload feature documentation

### External Resources
- OpenAI API Documentation: https://platform.openai.com/docs
- Flask Documentation: https://flask.palletsprojects.com/
- Python Documentation: https://docs.python.org/3/

---

**Student Project - November 2025**

Built with:
- OpenAI GPT-4 and GPT-4o
- Flask Web Framework
- Python 3.11+

---

**Happy Chatting! 🚀**

For questions or issues, please refer to the troubleshooting section or check the additional documentation files.
