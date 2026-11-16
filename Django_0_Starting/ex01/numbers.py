

def fill_nb():
    with open("numbers.txt", "r", encoding="utf-8") as file:
        nb = ""
        for line in file:
            for caractere in line:
                if caractere.isdigit():
                    nb += caractere
                elif caractere == ",":
                    print(nb)
                    nb = ""
        print(nb)
        nb = ""


if __name__ == "__main__":
    fill_nb()
