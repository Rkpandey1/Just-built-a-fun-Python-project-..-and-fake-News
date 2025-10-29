import random

subjects = [
    "Shah Rukh Khan",
    "Ananya",
    "Virat Kohli",
    "Nirmala Sitharaman",
    "A Mumbai cat",
    "Prime Minister Modi",
    "An auto rickshaw driver from Delhi"
]

actions = [
    "launches",
    "cancels",
    "dances with",
    "eats makhana",
    "declares war on",
    "orders",
    "celebrates"
]

places_or_things = [
    "at Red Fort",
    "in Mumbai local train",
    "a plate of samosa",
    "at Ganga Ghat",
    "at India Gate",
    "during IPL match",
    "job in Dashtoon"
]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headline = f"BREAKING NEWS: {subject} {action} {place_or_thing}!"
    print("\n" + headline)

    user_input = input("\nDo you want another headline? (yes/no): ").strip().lower()
    if user_input == "no":
        print("\nThanks for using the Fake News Headline Generator! Have a fun day!")
        break
