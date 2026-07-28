import sys


def create_dictionnary():

    states = {
        "Oregon": "OR",
        "Alabama": "AL",
        "New Jersey": "NJ",
        "Colorado": "CO"
        }
    capital_cities = {
        "OR": "Salem",
        "AL": "Montgomery",
        "NJ": "Trenton",
        "CO": "Denver"
        }
    for capital, code in states.items():
        print(capital, code)

    for key, capital in capital_cities.items():
        print(key, capital)


def main():
    if (len(sys.argv) != 2):
        sys.exit()
    create_dictionnary()


if __name__ == "__main__":
    main()
