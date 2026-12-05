with open("adventOfCode/2026/input.txt", encoding="UTF-8", mode="r") as file:
    # with open('adventOfCode/2025/test.txt', encoding="UTF-8", mode= "r") as file:
    lignes = file.read().splitlines()

matrice = []
for ligne in lignes:
    matrice.append(list(ligne))

square = 0
for i in range(len(matrice)):
    for j in range(len(matrice[0])):
        if matrice[i][j] == "#":
            for k in range(i + 1, len(matrice)):
                if matrice[k][j] == "#":
                    for l in range(j + 1, len(matrice[0])):
                        if (
                            matrice[i][l] == "#"
                            and matrice[k][l] == "#"
                            and (k - i) == (l - j)
                        ):
                            square += 1
print(square)
