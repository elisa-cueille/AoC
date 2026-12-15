import re

with open("adventOfCode/2026/input.txt", encoding="UTF-8", mode="r") as file:
    # with open('adventOfCode/2025/test.txt', encoding="UTF-8", mode= "r") as file:
    lignes = file.read()


def push(nbr, add):
    if nbr == "0":
        return add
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



def transform(nbr, i):

    if "bksp" in i:
        nbr = bksp(nbr)
    elif "oct" in i:
        nbr = octal(nbr)
    elif "->" in i:
        i = i[1:-1]
        x, y = i.split("->")
        nbr = mutation(nbr, x, y)
    elif "/" in i:
        i = i[2:-1]
        nbr = divise(nbr, i)
    elif "*" in i:
        i = i[2:-1]
        nbr = multi(nbr, i)
    else:
        nbr = push(nbr, i[1:-1])
    return nbr

nombres = set()
taille = -1
current = ["0"]
current = set(current)
while taille != len(nombres):
    ajout = set()
    taille = len(nombres)
    for n in current:
        nombres.add(int(n))
        for c in lignes:
            nbr = transform(n, c)
            if len(str(int(nbr))) <= 4:
                nombres.add(int(nbr))
                ajout.add(nbr)
    current = set(ajout)

print(sum(nombres))
