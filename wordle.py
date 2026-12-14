import random as rand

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


print("\n W O R D L E")
while True:
    lang = input("please enter your prefered language, supported languages are:\nDanish [da]\nEnglish [en]\n: ").lower()
    if lang in ["da","en"]:
        break

with open("ordbog_"+lang, encoding="utf-8") as file:
    linjer = file.read().splitlines()

ans = rand.choice(linjer)
ans_list = list(ans)
guess_no = 1
max_guesses = 6

print("Svaret har " + str(len(ans)) + " bogstaver")

while True:
    guess = input("Gæt nummer: " + str(guess_no) + ": ").lower()
    while len(guess) != len(ans) or guess not in linjer:
        print("incorect length or word not recognised")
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