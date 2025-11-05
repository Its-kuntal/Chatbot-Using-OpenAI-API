"""
ChatBot.py - Terminal/Console Based ChatBot Interface

This module provides a simple command-line interface for the OpenAI ChatBot.
It allows users to interact with the AI through terminal input/output.

Features:
- Terminal-based chat interface
- Conversation history maintained during session
- Simple input/output for quick interactions
- Easy to integrate into other scripts

Author: Student Project
Date: November 2025
"""

# Import the OpenAIBot class from BotDefinition module
from BotDefinition import OpenAIBot

# ===== Model Selection =====
# Choose which OpenAI model to use for the chatbot
# Uncomment one of the following options:

# engine = "gpt-3.5-turbo"      # Faster, cheaper, good for simple tasks
# engine = "gpt-3.5-turbo-16k"  # Handles longer conversations
engine = "gpt-4"                # Most capable, best for complex tasks

"""
Model Information:
- gpt-3.5-turbo: Fast and cost-effective, suitable for most conversations
- gpt-3.5-turbo-16k: Same as above but with larger context window (16K tokens)
- gpt-4: Most advanced model, better reasoning and accuracy
"""

# ===== Initialize ChatBot =====
"""
Create a ChatBot instance.

Each instance of OpenAIBot maintains its own conversation history and context.
The conversation history is preserved throughout the session until the program ends
or the user types 'End Chat'.
"""
chatbot = OpenAIBot(engine)

# ===== Main Chat Loop =====
print("=" * 60)
print("AI ChatBot - Terminal Interface")
print("=" * 60)
print("Type your message and press Enter to chat.")
print("Type 'End Chat' to exit the program.")
print("=" * 60)
print()

# Infinite loop to keep the chat running
while True:
    # Get user input from terminal
    # The prompt is minimal to keep the interface clean
    prompt = input("You: ")

    # ===== Check for Exit Command =====
    # User can stop the chat by sending 'End Chat' (case-insensitive)
    if prompt.upper() == 'END CHAT':
        print("\nThank you for chatting! Goodbye! 👋")
        break

    # ===== Skip Empty Messages =====
    # Don't process if user just pressed Enter without typing
    if not prompt.strip():
        continue

    # ===== Generate AI Response =====
    # Call the chatbot to get a response based on user's prompt
    # The chatbot maintains conversation history automatically
    response = chatbot.generate_response(prompt)
    
    # ===== Display Response =====
    # Print the AI's response to the terminal
    if response:
        print(f"\nAI: {response}\n")
    else:
        print("\n⚠️ Error: Could not generate response. Please try again.\n")