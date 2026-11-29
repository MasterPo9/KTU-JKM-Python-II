clear = "\033[2J\033[H"

print("Ar jūs norite prisijungti į savo paskyrą, ar prisiregistruoti?\nJeigu jūs norite prisijungti, paspauskite 1.\nJeigu jūs norite prisiregistruoti, paspauskite 2.")
action = input("Pasirinkite veiksmą... ")
try:
    with open("duomenys.txt", "r") as f:
        for line in f:
            emails = line.split(";")[0]
            passwords = line.split(";")[1].strip()
except FileNotFoundError:
    emails = []
    passwords = []


if action == "1":
    print(clear, end="")
    userEmail = input("Įveskite savo elektroninio pašto adresą: ")
    if "@" not in userEmail:
        print("Negalimas paštas!")
        exit()
    if userEmail not in emails:
        print("Jūs neesate užsiregistraves!")
        exit()
    else:
        print(clear, end="")
        userPassword = input("Įveskite savo paskyros slaptažodį: ")
        if passwords[emails.index(userEmail)] == userPassword:
            print(clear, end="")
            print("Jūs sėkmingai prisijungėte į savo paskyrą!")
        else:
            print(clear, end="")
            print("Jūs įvedėte neteisingą slaptažodį!")

elif action == "2":
    print(clear, end="")
    userEmail = input("Įveskite savo elektroninį paštą, su kurio norėtumėte susikurti paskyrą: ")
    if "@" not in userEmail:
        print("Negalimas paštas!")
        exit()
    elif userEmail in emails:
        print("Su šiuo elektroniniu paštu paskyra yra jau sukurta!")
    else:
        print(clear, end="")
        print("Prisiminkite, kad jūsų slaptažodis turėtų būti nors 8 simbolių ilgio.")
        userPassword = input("Sukurkite slaptažodį jūsų paskyrai: ")
        if len(userPassword) < 8:
            print(clear, end="")
            print("Jūsų slaptažodis yra per trumpas!")
        else:
            with open("duomenys.txt", "a") as f:
                f.write(userEmail+ ";" + userPassword + "\n")
            print(clear, end="")
            print("Jūs sėkmingai prisiregistravote!")
