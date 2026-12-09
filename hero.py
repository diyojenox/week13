import random

def new_hero(name):
    return {"name": name,
            "level": 1,
            "gold": 0,
            "last_played": ""}

def adventure():
    gold = random.randint(5, 30)
    enemy = random.choice(["slime", "goblin", "bat", "dragon"])
    return gold, enemy

x = new_hero("Alice")

print(f"Hero: {x['name']}, Level: {x['level']}, Gold: {x['gold']}, Last Played: {x['last_played']}")