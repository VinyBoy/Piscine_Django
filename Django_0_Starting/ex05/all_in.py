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

    capitals = {capital: code for code, capital in capital_cities.items()}
    state_names = {state: code for state, code in states.items()}

    for word in city:
        if word == "":
            continue
        if word in capitals:
            code = capitals[word]
            state = next(state for state, state_code in states.items()
                          if state_code == code)
            print(f"{word} is the capital of {state}")
        elif word in state_names:
            code = state_names[word]
            print(f"{word}'s capital is {capital_cities[code]}")
        else:
            print(f"{word} is neither a capital city nor a state")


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
