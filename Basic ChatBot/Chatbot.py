def get_response(user_input):
    """Processes user input using rule-based if-elif logic to return a response."""
    text = user_input.strip().lower()
    if text in ["hello", "hi", "hey", "greetings"]:
        return "Hi there! How can I help you today?"
        
    elif "how are you" in text:
        return "I'm just a script running on your machine, but I'm doing great! Thanks for asking."
        
    elif "what is your name" in text:
        return "I am AlphaBot, a simple rule-based assistant."
        
    elif "help" in text:
        return "I can chat with you! Try saying 'hello', ask how I am, or say 'bye' to leave."
        
    elif text in ["bye", "goodbye", "exit", "quit"]:
        return "Goodbye! Have a fantastic day."
        
    else:
        return "I'm not quite sure how to respond to that. Try saying 'help'!"

def start_chat():
    """Manages the continuous loop for standard input/output."""
    print("="*40)
    print("   ALPHABOT: YOUR BASIC CHATBOT")
    print("="*40)
    print("Type 'bye' or 'exit' at any time to end the conversation.\n")
    
    while True:
        user_message = input("You: ")
        
        if not user_message:
            continue
            
        bot_reply = get_response(user_message)
        print(f"AlphaBot: {bot_reply}")
        
        if bot_reply.startswith("Goodbye"):
            break

if __name__ == "__main__":
    start_chat()
    