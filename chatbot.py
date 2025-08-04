# chatbot.py
def chatbot_response(user_input):
    user_input = user_input.lower()
    if "hello" in user_input:
        return "Hi! How can I help you today?"
    elif "price" in user_input:
        return "Our service starts at ₹99 per month."
    elif "bye" in user_input:
        return "Goodbye! Have a nice day!"
    else:
        return "I'm sorry, I didn't understand that."