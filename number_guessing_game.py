import random
import time

def print_slow(text, delay=0.03):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def game_play():
    number = random.randint(1, 100)
    print_slow("🤖 Hello, challenger! Welcome to the Number Guessing Game!")
    print_slow("I'm thinking of a number between 1 and 100... 🧠")
    print_slow("Can you outsmart me? 😈")

    mode = input("\n🎮 Choose your difficulty (easy/hard): ").lower()
    if mode == "easy":
        attempts = 10
        print_slow("🧸 Going easy on yourself, huh? 10 attempts it is.")
    elif mode == "hard":
        attempts = 5
        print_slow("🔥 Hardcore mode. Only 5 tries. Impressive...")
    else:
        print_slow("❌ That's not a valid mode. Game over before it began.")
        return

    while attempts > 0:
        print(f"\n🕹️ Attempts left: {attempts}")
        guess = int(input("📍 Your guess: "))


        if guess == number:
            print_slow(f"\n🎉 BOOM! You guessed it! The number was {number}!")
            print_slow("You win this round... but I'll be back. 🤖")
            return
        elif guess > number:
            print_slow("📈 Too high! Come back down.")
        else:
            print_slow("📉 Too low! Aim higher.")

        attempts -= 1

    print_slow(f"\n💀 Out of attempts! The number was {number}. Better luck next time.")
    print_slow("I remain undefeated... for now. 🤖")


while True:
    game_play()
    again = input("\n🔁 Play again? (yes/no): ").lower()
    if again != "yes":
        print_slow("\n🫡 Respect. Until we meet again, human.")
        break
