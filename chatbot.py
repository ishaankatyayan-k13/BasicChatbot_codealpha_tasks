# Basic rule based chatbot - CodeAlpha Task 4

def get_reply(msg):
    msg = msg.lower().strip()

    if msg in ["hello", "hi", "hey"]:
        return "Hi!"
    elif msg == "how are you":
        return "I'm fine, thanks!"
    elif msg in ["what is your name", "your name"]:
        return "I'm a simple chatbot made in Python."
    elif msg in ["thanks", "thank you"]:
        return "You're welcome!"
    elif msg in ["bye", "goodbye"]:
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that yet."


def main():
    print("Chatbot is ready. Type 'bye' to exit.")
    while True:
        user = input("You: ")
        reply = get_reply(user)
        print("Bot:", reply)
        if reply == "Goodbye!":
            break


if __name__ == "__main__":
    main()
