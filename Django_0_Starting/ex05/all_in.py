import sys


def print_capital_cities(city: list):
    """find the capital cities on dictionnary"""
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
    state_code = ""
    for word in city:
        if word == "":
            continue
        found = False
        for key, value in capital_cities.items():
            if word == value:
                state_code = key
                for key, value in states.items():
                    if state_code == value:
                        print(f"{word} is the capital of {key}")
                        found = True
                        state_code = ""
                        break
                break
            elif found is False:
                print(f"{word} is not a capital city")
                break


def find_str(arg: str) -> list:
    """Browse the str and sort in list"""
    if ",," in arg:
        sys.exit()
    new = {}
    new = arg.split(",")

    for i in range(len(new)):
        new[i] = new[i].strip().title()
    return new


def main():
    """Entrypoint of my prgm"""
    if (len(sys.argv) != 2):
        sys.exit()
    arg = sys.argv[1]
    city = find_str(arg)
    print_capital_cities(city)


if __name__ == "__main__":
    main()
