"""Number Guessing Game & Word Counter"""
import random
from pathlib import Path

def guessing_game():
    secret = random.randint(1, 100)
    attempts = 0
    print("\nI selected a number from 1 to 100.")
    while True:
        try:
            guess = int(input("Your guess (0 to quit): "))
        except ValueError:
            print("Enter a whole number.")
            continue
        if guess == 0:
            print("Game ended. The number was", secret)
            break
        if not 1 <= guess <= 100:
            print("Choose a number between 1 and 100.")
            continue
        attempts += 1
        if guess < secret:
            print("Too low. Try again!")
        elif guess > secret:
            print("Too high. Try again!")
        else:
            score = max(0, 100 - (attempts - 1) * 10)
            print(f"Correct! Attempts: {attempts}. Score: {score}")
            break

def word_counter():
    path_text = input("Enter a text file path (or press Enter to create sample.txt): ").strip()
    path = Path(path_text) if path_text else Path("sample.txt")
    if not path.exists() and not path_text:
        path.write_text("Python is easy to learn. Python is useful.", encoding="utf-8")
        print("Created sample.txt for you.")
    try:
        content = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        print("Could not read file:", error)
        return
    words = content.split()
    frequencies = {}
    for word in words:
        cleaned = word.strip(".,!?;:()[]{}\"'").lower()
        if cleaned:
            frequencies[cleaned] = frequencies.get(cleaned, 0) + 1
    print("\n--- Word Count Report ---")
    print("File:", path)
    print("Words:", len(words))
    print("Characters:", len(content))
    print("Unique words:", len(frequencies))
    print("\nWord frequencies:")
    for word, count in sorted(frequencies.items(), key=lambda item: (-item[1], item[0])):
        print(f"{word}: {count}")

def main():
    while True:
        print("\n===== NUMBER GAME & WORD COUNTER =====")
        print("1. Number guessing game\n2. Word counter\n3. Exit")
        choice = input("Choose: ").strip()
        if choice == "1": guessing_game()
        elif choice == "2": word_counter()
        elif choice == "3": break
        else: print("Invalid choice.")

if __name__ == "__main__":
    main()
