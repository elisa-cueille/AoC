with open("adventOfCode/2026/input.txt", encoding="UTF-8", mode="r") as file:
    # with open('adventOfCode/2025/test.txt', encoding="UTF-8", mode= "r") as file:
    lignes = file.read()

distance = 0
lignes = "r" + lignes
lignes = list(lignes)
pattern = "roygbv"
sens = "rvbgyo"
lignes.sort(key=lambda x: sens.index(x), reverse=False)
dico = {}

for i in pattern:
    for j in pattern:
        if i != j:
            if pattern.index(i) > pattern.index(j):
                dico[i + j] = len(pattern) - pattern.index(i) + pattern.index(j)
            else:
                dico[i + j] = pattern.index(j) - pattern.index(i)
        else:
            dico[i + i] = len(pattern)

for i in range(len(lignes) - 1):
    distance += dico[lignes[i] + lignes[i + 1]]


