import math

with open("adventOfCode/2026/input.txt", encoding="UTF-8", mode="r") as file:
    # with open('adventOfCode/2025/test.txt', encoding="UTF-8", mode= "r") as file:
    lignes = file.read().splitlines()

matrice = []
for ligne in lignes:
    matrice.append(list(ligne))

points = set()
ordre = []
square = 0
for i in range(len(matrice)):
    for j in range(len(matrice[0])):
        if matrice[i][j] == "#":
            points.add((i, j))
            ordre.append((i, j))

for i in range(len(ordre)):
    A = ordre[i]
    x, y = A
    for j in range(i + 1, len(ordre)):
        B = ordre[j]
        x2, y2 = B

        xm = (x + x2) / 2
        ym = (y + y2) / 2

        dx = (x2 - x) / 2
        dy = (y2 - y) / 2

        C = (xm - dy, ym + dx)
        D = (xm + dy, ym - dx)

        if C in points and D in points:
            square += 1


print(square // 2)
