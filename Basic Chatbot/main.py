def chatbot():
    print("Chatbot: Hello! I am your simple assistant. Type 'bye' to exit.")
    
    while True:
        # Get input and convert to lowercase for easy matching
        user_input = input("You: ").lower()
        
        # Logic to match inputs to responses
        if "hello" in user_input or "hi" in user_input:
            print("Chatbot: Hi there! How can I help you today?")
        elif "how are you" in user_input:
            print("Chatbot: I'm just a series of functions, but I'm working great!")
        elif "what is your name" in user_input:
            print("Chatbot: You can call me PythonBot.")
        elif "bye" in user_input:
            print("Chatbot: Goodbye! Have a great day!")
            break
        else:
            print("Chatbot: I'm sorry, I don't understand that.")

if __name__ == "__main__":
    chatbot()