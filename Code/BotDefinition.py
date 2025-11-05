"""
BotDefinition.py - OpenAI ChatBot Core Module

This module defines the OpenAIBot class which handles all AI interactions including:
- Text-based conversations using GPT-4
- Image analysis using GPT-4 Vision (GPT-4o)
- PDF document text extraction and analysis
- Conversation history management

Author: Student Project
Date: November 2025
"""

import os
import base64
from openai import OpenAI
from dotenv import load_dotenv
import PyPDF2
from io import BytesIO

# Load environment variables from .env file
# This allows secure storage of API keys without hardcoding
load_dotenv()

# Get API key from environment variable
# The API key is stored in .env file for security purposes
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY environment variable is not set. Please set it in the .env file.")

# Initialize OpenAI client with the API key
client = OpenAI(api_key=api_key)

class OpenAIBot:
    """
    A chatbot class that interfaces with OpenAI's GPT models.
    
    This class manages:
    - Conversation context and history
    - Text-based chat interactions
    - Image analysis capabilities
    - PDF document processing
    
    Attributes:
        conversation (list): Stores the entire conversation history
        engine (str): The OpenAI model to use (e.g., 'gpt-4')
    """
    
    def __init__(self, engine):
        """
        Initialize the OpenAI Bot with a specific model engine.
        
        Args:
            engine (str): The OpenAI model identifier (e.g., 'gpt-4', 'gpt-3.5-turbo')
        """
        # Initialize conversation with a system message that defines bot behavior
        self.conversation = [{"role": "system", "content": "You are a helpful assistant that can analyze images and documents."}]
        self.engine = engine
    
    def add_message(self, role, content):
        """
        Add a message to the conversation history.
        
        This method maintains the conversation context by storing all messages.
        
        Args:
            role (str): The role of the message sender ('user', 'assistant', or 'system')
            content (str or list): The message content (text or multimodal content)
        """
        self.conversation.append({"role": role, "content": content})
    
    def extract_text_from_pdf(self, pdf_file):
        """
        Extract text content from a PDF file.
        
        This method reads through all pages of a PDF and extracts readable text.
        Note: Works best with text-based PDFs. Scanned/image-based PDFs may not work well.
        
        Args:
            pdf_file: A file object or file-like object containing PDF data
            
        Returns:
            str: Extracted text from all PDF pages, or None if extraction fails
        """
        try:
            # Create a PDF reader object
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            text = ""
            
            # Iterate through all pages and extract text
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
                
            return text.strip()
        except Exception as e:
            print(f'Error extracting PDF text: {e}')
            return None
    
    def encode_image_to_base64(self, image_file):
        """
        Encode an image file to base64 format.
        
        Base64 encoding is required to send images to GPT-4 Vision API.
        
        Args:
            image_file: A file object or file-like object containing image data
            
        Returns:
            str: Base64 encoded string of the image, or None if encoding fails
        """
        try:
            # Read the image file and encode it to base64
            return base64.b64encode(image_file.read()).decode('utf-8')
        except Exception as e:
            print(f'Error encoding image: {e}')
            return None
    
    def generate_response(self, prompt, image_base64=None, pdf_text=None):
        """
        Generate an AI response to user input.
        
        This method handles three types of inputs:
        1. Text-only conversations
        2. Image analysis (using GPT-4 Vision)
        3. PDF document analysis
        
        Args:
            prompt (str): The user's text input/question
            image_base64 (str, optional): Base64 encoded image for vision analysis
            pdf_text (str, optional): Extracted text from PDF document
            
        Returns:
            str: The AI-generated response, or error message if generation fails
        """
        try:
            # Prepare the message content based on input type
            if image_base64:
                # For images, use GPT-4 Vision format with multimodal content
                message_content = [
                    {"type": "text", "text": prompt},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_base64}"
                        }
                    }
                ]
                # Add the multimodal message to conversation
                self.conversation.append({"role": "user", "content": message_content})
                
            elif pdf_text:
                # For PDFs, combine the prompt with extracted document text
                combined_prompt = f"{prompt}\n\nDocument content:\n{pdf_text}"
                self.add_message("user", combined_prompt)
                
            else:
                # Regular text-only message
                self.add_message("user", prompt)
            
            # Use GPT-4o (with vision) for images, otherwise use the specified engine
            model = "gpt-4o" if image_base64 else self.engine
            
            # Make API request to OpenAI
            response = client.chat.completions.create(
                model=model,
                messages=self.conversation
            )
            
            # Extract the AI's response from the API result
            assistant_response = response.choices[0].message.content.strip()
            
            # Add the AI's response to conversation history for context
            self.add_message("assistant", assistant_response)
            
            return assistant_response
            
        except Exception as e:
            # Handle any errors that occur during API communication
            print(f'Error Generating Response: {e}')
            return f"Error: {str(e)}"