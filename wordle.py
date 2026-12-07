import random as rand

with open("/Users/cdgn/wordle/ordbog", encoding="utf-8") as file:
    linjer = file.read().splitlines()

def vurder(guess):
    global ans
    resultat = ["⬛"] * len(ans)
    resterende = list(ans)

    # 1. gennemløb: rigtigt sted (grøn)
    for i in range(len(ans)):
        if guess[i] == ans[i]:
            resultat[i] = "🟩"
            resterende[i] = None

    # 2. gennemløb: findes i ordet, men et andet sted (gul)
    for i in range(len(ans)):
        if resultat[i] == "⬛" and guess[i] in resterende:
            resultat[i] = "🟨"
            resterende[resterende.index(guess[i])] = None

    return "".join(resultat)

ans = rand.choice(linjer)

ans_list = list(ans)
guess_no = 1
max_guesses = 6

print("\n W O R D L E")
print("Svaret har " + str(len(ans)) + " bogstaver")

while True:
    guess = input("Gæt nummer: " + str(guess_no) + ": ").lower()
    while len(guess) != len(ans):
        print("incorect length")
        guess = input("Gæt nummer: " + str(guess_no) + ": ").lower()
    guess_no += 1

    if guess == ans:
        print("Du gættede rigtigt, svaret var: " + ans + "\n")
        break

    print(" ".join(guess.upper()))
    print(vurder(guess))

    if guess_no > max_guesses:
        print("Du tabte, svaret var: " + ans)
        break