# Simple ChatBot
def Chatbot_response(user_choice):
    user_choice =user_choice.lower()

    if 'hello' in user_choice or 'hi' in user_choice:
        return " Hello! How Can I Help You Today"

    elif 'how are you ' in user_choice:
        return "I'm  Doing Great ,Thank You For Asking"

    elif 'your name' in user_choice:
        return "I am Simple Python Chatbot Created By You "

    elif 'bye' in user_choice:
        return " GoodBye! Have a Good Day "

    else:
        return" Sorry! I Did'nt Understand That."

    print("Wellcome to Our ChatBot")
    print ("Chatbot: Hello! Type something (type 'bye' to exit)") 

    while(True):
        user=input("You: ")
        
        response =Chatbot_response(user)

        print("ChatBot: " ,response)

        if 'bye' in user.lower:
            break


