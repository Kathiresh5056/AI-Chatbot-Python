import subprocess
import json

messages = []

print("AI Chatbot (FREE - Local LLM Demo) (type 'exit' to quit)\n")
print("This chatbot demonstrates an AI conversation.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    responses = {
        "hello": "Hi! How can I help you today?",
        "hey": "Hey there! What's on your mind?",
        "how are you": "I'm doing great, thanks for asking! How are you?",
        "what is your name": "I'm an AI chatbot! You can call me ChatBot.",
        "help": "I'm here to chat with you! Ask me anything.",
    }
    
    user_lower = user_input.lower()
    reply = None
    
    for keyword, response in responses.items():
        if keyword in user_lower:
            reply = response
            break
    
    
    if not reply:
        if any(word in user_lower for word in ["?", "how", "why", "what", "where", "when", "who"]):
            reply = "That's an interesting question! Feel free to ask me anything."
        elif any(word in user_lower for word in ["thanks", "thank you", "great", "awesome", "nice"]):
            reply = "Glad you think so! Anything else I can help with?"
        else:
            reply = "That's interesting! Tell me more."
    
    print("Chatbot:", reply)
    messages.append({"role": "user", "content": user_input})
    messages.append({"role": "assistant", "content": reply})