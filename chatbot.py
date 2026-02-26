print(" Hello! I am your Chatbot.")
print("Type 'bye' to exit.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "hello":
        print("Bot: Hi there! How can I help you?")

    elif user_input == "how are you":
        print("Bot: I'm fine! Thanks for asking ")

    elif user_input == "your name":
        print("Bot: I am a simple Python Chatbot.")

    elif user_input == "help":
        print("Bot: You can say hello, ask my name.")
        
    elif user_input == "service desk":
        print("Bot: Service Desk handles technical support issues.")

    elif user_input == "bye":
        print("Bot: Goodbye! Have a nice day ")
        break

    else:
        print("Bot: Sorry, I don't understand that.")