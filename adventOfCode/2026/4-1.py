import re

with open("adventOfCode/2026/input.txt", encoding="UTF-8", mode="r") as file:
    # with open('adventOfCode/2025/test.txt', encoding="UTF-8", mode= "r") as file:
    lignes = file.read().splitlines()

lettres = "rgoybv"

instructions = 0
for ligne in lignes:
    trouve = False
    i = 0
    while not (trouve):
        i += 1

        pattern = ligne[:i]
        trouve = True
        nbr = len(ligne) // len(pattern)
        if len(ligne) // len(pattern) != len(ligne) / len(pattern):
            nbr += 1
        for j in range(nbr):
            test = ligne[
                len(pattern)
                * (j + 1) : min(len(pattern) * (j + 1) + (len(pattern)), len(ligne))
            ]
            if len(test) < 1:
                continue
            for k in range(len(test)):
                if test[k] == "?":
                    continue
                if test[k] == pattern[k]:
                    continue
                if test[k] != pattern[k] and pattern[k] != "?":
                    trouve = False
                    break
                if test[k] != pattern[k] and pattern[k] == "?":
                    pattern = pattern[:k] + test[k] + pattern[k + 1 :]
            if not (trouve):
                break

    instructions += i
print(instructions)
