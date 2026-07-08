#Mental Health Assistant
#Name: Grace Mwai

def get_response(mood):
    mood = mood.lower()
    if any(word in mood for word in ["suicidal", "kill myself", "want to die", "hopeless"]):
        return (
            "I'm really sorry you're feeling this way . You're not alone, and your life matters.\n"
            "Please consider reaching out to someone immediately:\n"
            " Befrienders Kenya: +254 722 178177\n"
            " Emergency Services: 999 \n"
            "If possible, talk to a trusted friend, family member, or counselor right now."
        )

    elif mood == "sad":
        return "I'm really sorry you're feeling this way . Try talking to someone you trust."
    elif mood == "stressed":
        return "Take a deep breath . Maybe step away and rest for a bit."
    elif mood == "happy":
        return "That's amazing ! Keep spreading the positivity!"
    elif mood == "angry":
        return "It's okay to feel angry. Try taking a walk or breathing slowly."
    elif mood == "tired":
        return "You deserve rest . Make sure to take care of yourself."
    else:
        return "I may not fully understand, but I'm here for you ."

def mental_health_assistant():
    print(f" Welcome to your Mental Health Assistant")
    print(f"Type 'exit' anytime to quit.\n")

    while True:
        mood = input("How are you feeling today? ")

        if mood.lower() == "exit":
            print(f"Take care of yourself . Goodbye!")
            break

        response = get_response(mood)
        print(response)
        print()
mental_health_assistant()