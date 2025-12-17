#Rule Based Ai Python Chatbot

import datetime
import time 
presentHour = datetime.datetime.now().hour

name=input("Enter your name : ")
if 5 <= presentHour <=11:
    print("Good Morning!", name)
elif 12 <= presentHour <=16:
    print("Good Afternoon!", name)
elif 17 <= presentHour <=23:
    print("Good Evening!", name)
else:
    print("Good Night!", name)



print("Welcome To Your Chatbot")
print("you can ask me basic questions , type 'bye' to exit from the bot")

#chatbot memory creation [dictionary of responses]

responeses = {
    "hi" : "Hello! How can I assist you today?",
    "how are you?" : "I'm just a program, but thanks for asking! How can I help you?",
    "what is your name?" : "I am your personal chat assistant.",
    "motivation" : "Believe in yourself! Every day is a new opportunity to achieve your goals.",
    "happy" : "Happiness is a choice! Focus on the positive things in life.",
    "what is python?" : "Python is a popular programming language known for its simplicity and versatility.",
    "which language are popular?" : "Some popular programming languages are Python, JavaScript, Java, C++, and Ruby.",
    "bye" : "Goodbye! Have a great day!"
}

# method / funtion to get response of chat bot
def getResponseOfBot(userinput):
    userinput = userinput.lower()  # convert input to lowercase for case-insensitive matching
    for key in responeses:
        if key in userinput:
            return responeses[key]

    return "I'm sorry, I don't understand that. Can you please rephrase?"

# take user input 
while True: 

    userinput=input("please ask your question : ")
    reply=getResponseOfBot(userinput)
    print("Bot Response: ",reply)

    if "bye" in userinput.lower():
        break