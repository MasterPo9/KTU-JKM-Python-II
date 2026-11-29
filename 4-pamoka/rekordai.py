vardas = input("vardas:")
taskai = int(input("taskai:"))

with open("rekordai.txt", "a") as f:
    f.write(f"{vardas};{taskai}\n")

biggestScore = 0

with open("rekordai.txt", "r") as f:
    data = [j.split(";") for j in [i.strip() for i in f.readlines()]]
    for line in data:
        if int(line[1]) > int(biggestScore):
            biggestScore = int(line[1])
            biggestName = line[0]

print(f"Rekordas: {biggestName} - {biggestScore}")
if vardas.strip() == biggestName.strip() and int(taskai) == int(biggestScore):
    print("Naujas rekordas!")
else:
    print("Rekordas nepagerintas")