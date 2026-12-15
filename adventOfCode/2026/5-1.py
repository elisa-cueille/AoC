import re

with open("adventOfCode/2026/input.txt", encoding="UTF-8", mode="r") as file:
    # with open('adventOfCode/2025/test.txt', encoding="UTF-8", mode= "r") as file:
    lignes = file.read()


def push(nbr, add):
    return nbr + add


def multi(nbr, mul):
    return str(int(nbr) * int(mul))


def divise(nbr, div):
    return str(int(nbr) // int(div))


def mutation(nbr, a, b):
    return nbr.replace(a, b)


def octal(nbr):
    return str(oct(int(nbr))[2:])


def bksp(nbr):
    if len(nbr) < 2:
        return "0"
    return nbr[:-1]

lignes = lignes.split(" ")

depart = 0
nombres = set()

combinaisons = []
for touche in lignes:
    combinaisons.append(tuple([touche]))
    for t in lignes:
        combinaisons.append(tuple([touche,t]))
        combinaisons.append(tuple([t,touche]))
        for l in lignes:
            combinaisons.append(tuple([touche,t,l]))
            combinaisons.append(tuple([touche,l,t]))
            combinaisons.append(tuple([t,touche,l]))
            combinaisons.append(tuple([l,touche,t]))
            combinaisons.append(tuple([l,t,touche]))
            combinaisons.append(tuple([t,l,touche]))

    
for c in set(combinaisons):
    start = "0"
    for i in c:
        if "bksp" in i:
            start = bksp(start)
        elif "oct" in i:
            start = octal(start)
        elif "->" in i:
            i = i[1:-1]
            x,y = i.split("->")
            start = mutation(start, x, y)
        elif "/" in i:
            i = i[2:-1]
            start = divise(start,i)
        elif "*" in i:
            i = i[2:-1]
            start = multi(start,i)
        else:
            start = push(start,i[1:-1])
    nombres.add(int(start))
print(sum(nombres))
