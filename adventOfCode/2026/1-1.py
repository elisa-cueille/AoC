import time

start_time = time.time()

import re
import os

with open("adventOfCode/2026/input.txt", encoding="UTF-8", mode="r") as file:
    # with open('adventOfCode/2025/test.txt', encoding="UTF-8", mode= "r") as file:
    lignes = file.read().splitlines()

dico = {}
for i in lignes:
    i = int(i)
    if i in dico:
        dico[i] += 1
    else:
        dico[i] = 1
nbr = []
while len(nbr) < 3:
    mv = max(dico.values())
    for cle in dico.keys():
        if dico[cle] == mv:
            nbr.append(cle)
            del dico[cle]
            break

print(nbr[0] * nbr[1] * nbr[2])
