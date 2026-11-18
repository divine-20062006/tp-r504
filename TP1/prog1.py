import fonction as f

print("hello, world!")

while True:
    a = int(input("Entrez un nombre (ou CTRL-C pour quitter) : "))
    b = int(input("Entrez un autre nombre (ou CTRL-C pour quitter) : "))

    res = f.puissance(a, b)
    print(f"Le résultat de {a} élevé à la puissance {b} est : {res}")