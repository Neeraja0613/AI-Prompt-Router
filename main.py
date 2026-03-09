from classifier import classify_intent
from router import route_and_respond
from logger import log_route

def main():
    print("AI Prompt Router (Type 'exit' to quit)\n")

    while True:
        user_message = input("You: ")
        if user_message.lower() == "exit":
            break

        intent_data = classify_intent(user_message)
        response = route_and_respond(user_message, intent_data)

        print(f"Detected intent: {intent_data['intent']} ({intent_data['confidence']})")
        print("AI:", response, "\n")

        log_route(intent_data['intent'], intent_data['confidence'], user_message, response)

if __name__ == "__main__":
    main()