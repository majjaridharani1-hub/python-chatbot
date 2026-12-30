print("Chatbot: Hello! Nenu mee chatbot ni.")
print("Chatbot: Exit ani type chesthe aagipotanu.")

while True:
    user = input("You: ").lower()

    if user == "hello" or user == "hi":
        print("Chatbot: Hello! Ela unnaru?")

    elif user == "how are you":
        print("Chatbot: I am fine. Thank you!")

    elif user == "what is your name":
        print("Chatbot: My name is Python Bot.")

    elif user == "exit":
        print("Chatbot: Bye! Have a nice day.")
        break

    else:
        print("Chatbot: Sorry, I don't understand.")