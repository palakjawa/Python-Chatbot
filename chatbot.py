#personal chat assistance

import datetime
import time 
name = input("enter your name : ")

presentHour = datetime.datetime.now().hour
if 5 <= presentHour <= 11:
    print("good morning, ",name )
elif 11 <= presentHour <= 17:
     print("good afternoon, ",name )
elif 17 <= presentHour <= 20:
     print("good evening , ",name )
else:
    print("good night," , name)


print("welcome to chatbot")
print("you can ask me basic questions , type 'bye' to exit from the bot ")
# chatbot memory creation[dictionary of responses]
responses = {
    "hello" : "hi welcome. How can i help you ?",
    "how are you" : "i am very fine . thankyou",
    "who are you": "i am smart ai chatbot",
    "motivate me": "keep going. every bug of your project makes you a better developer ",
    "happy" : "great to hear that",
    "functions kya hote h": "jakr chapter 7 m pdhoo "
 }
#method/function to get response of chatbot 
def getResponseofBot(userQuestion):
    userQuestion = userQuestion.lower()
    for eachKey in responses:
        if eachKey in userQuestion:
            return responses [eachKey]
        
    return "i m not able to tell that yet"
#take user input
while True:
    userInput = input("please ask your question : ")
    reply = getResponseofBot(userInput)
    print("bot response : ", reply )

    if "bye" in userInput.lower():
        print("Bot: Goodbye! Have a nice day.")
        break 
  