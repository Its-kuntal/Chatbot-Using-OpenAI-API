"""
GuiChatBot.py - Flask Web Application for AI ChatBot

This module implements a web-based GUI for the OpenAI ChatBot using Flask framework.
Features include:
- Modern, responsive web interface
- Text-based conversations
- Image upload and analysis
- PDF document upload and processing
- Real-time chat interactions

Author: Student Project
Date: November 2025
"""

# Importing required libraries
from flask import Flask, render_template, request, jsonify
from BotDefinition import OpenAIBot
import os
from werkzeug.utils import secure_filename

# Initialize Flask application
app = Flask(__name__)

# ===== Configuration Settings =====
# Directory where uploaded files will be temporarily stored
UPLOAD_FOLDER = 'uploads'

# Define allowed file extensions for security
# Only these file types can be uploaded
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp', 'pdf'}

# Maximum file size: 20 MB
# This prevents server overload from large files
MAX_FILE_SIZE = 20 * 1024 * 1024  # 20 MB in bytes

# Create upload folder if it doesn't exist
# This ensures the application can store uploaded files
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Apply configuration to Flask app
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# ===== Initialize ChatBot =====
# Create a global chatbot instance using GPT-4 model
# This maintains conversation context across requests
chatbot = OpenAIBot("gpt-4")

# ===== Helper Functions =====
def allowed_file(filename):
    """
    Validate if the uploaded file has an allowed extension.
    
    This function checks if the file extension is in the ALLOWED_EXTENSIONS set.
    Used for security to prevent uploading of executable or harmful files.
    
    Args:
        filename (str): Name of the file to validate
        
    Returns:
        bool: True if file extension is allowed, False otherwise
    """
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# ===== Flask Routes =====
@app.route('/')
def index():
    """
    Serve the main chat interface (homepage).
    
    This route renders the HTML template containing the chat GUI.
    
    Returns:
        Rendered HTML template for the chat interface
    """
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """
    Handle chat requests from the frontend.
    
    This route processes:
    1. Text messages from users
    2. Uploaded images for analysis
    3. Uploaded PDF documents for processing
    
    The function extracts user input, processes any uploaded files,
    and returns the AI-generated response.
    
    Returns:
        str or JSON: AI response or error message
        
    HTTP Status Codes:
        200: Success
        400: Bad request (missing prompt or invalid file)
        500: Server error
    """
    try:
        # ===== Extract User Input =====
        # Get the text prompt from the form data
        prompt = request.form.get('prompt', '')
        
        # Validate that a prompt was provided
        if not prompt:
            return jsonify({'error': 'No prompt provided'}), 400

        # ===== Handle Special Commands =====
        # Allow user to end the chat session
        if prompt.upper() == 'END CHAT':
            return 'Chat ended. Refresh to start a new conversation.'

        # ===== Initialize File Processing Variables =====
        image_base64 = None  # Will store base64 encoded image
        pdf_text = None      # Will store extracted PDF text
        
        # ===== Process Uploaded Files =====
        if 'file' in request.files:
            file = request.files['file']
            
            # Check if file exists and has valid extension
            if file and file.filename and allowed_file(file.filename):
                # Secure the filename to prevent directory traversal attacks
                filename = secure_filename(file.filename)
                
                # Extract file extension to determine file type
                file_ext = filename.rsplit('.', 1)[1].lower()
                
                # Reset file pointer to beginning (in case it was read before)
                file.seek(0)
                
                # ===== Handle PDF Files =====
                if file_ext == 'pdf':
                    # Extract text from PDF using the chatbot's PDF processing method
                    pdf_text = chatbot.extract_text_from_pdf(file)
                    
                    # Validate that text extraction was successful
                    if not pdf_text:
                        return jsonify({'error': 'Could not extract text from PDF'}), 400
                        
                # ===== Handle Image Files =====
                else:
                    # Encode image to base64 for GPT-4 Vision API
                    image_base64 = chatbot.encode_image_to_base64(file)
                    
                    # Validate that image encoding was successful
                    if not image_base64:
                        return jsonify({'error': 'Could not process image'}), 400

        # ===== Generate AI Response =====
        # Call the chatbot with prompt and any processed file data
        response = chatbot.generate_response(
            prompt, 
            image_base64=image_base64, 
            pdf_text=pdf_text
        )
        
        # ===== Return Response =====
        if response:
            return response
        else:
            return jsonify({'error': 'Failed to generate response'}), 500
            
    except Exception as e:
        # ===== Error Handling =====
        # Log the error for debugging
        print(f"Error in chat route: {e}")
        
        # Return error message to client
        return jsonify({'error': str(e)}), 500

# ===== Application Entry Point =====
if __name__ == '__main__':
    """
    Run the Flask development server.
    
    Debug mode is enabled for development purposes:
    - Shows detailed error messages
    - Auto-reloads when code changes
    - Should be disabled in production
    """
    app.run(debug=True)