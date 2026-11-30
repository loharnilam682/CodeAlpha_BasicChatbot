def chatbot_response(message):
    message = message.lower().strip()

    if message == "hello" or message == "hi":
        return "Hi!"

    elif message == "how are you":
        return "I'm fine, thanks!"

    elif message == "what is your name":
        return "I'm CodeAlpha Chatbot."

    elif message == "bye":
        return "Goodbye!"

    else:
        return "Sorry, I don't understand."


print("Welcome to CodeAlpha Chatbot!")
print("Type 'bye' to exit.")

while True:
    message = input("\nYou: ")

    reply = chatbot_response(message)
    print("Chatbot:", reply)

    if message.lower().strip() == "bye":
        break

print("Chat ended.")
