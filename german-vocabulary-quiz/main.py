import random

words = {
    "Haus": "ev",
    "Auto": "araba",
    "Wasser": "su",
    "Buch": "kitap",
    "Baum": "ağaç"
}

score = 0

print("German Vocabulary Quiz")
print("-----------------------")

for i in range(5):
    german_word = random.choice(list(words.keys()))

    answer = input(f"What is the Turkish meaning of '{german_word}'? ").lower()

    if answer == words[german_word]:
        print("Correct!\n")
        score += 1
    else:
        print(f"Wrong! Correct answer: {words[german_word]}\n")

print(f"Final Score: {score}/5")