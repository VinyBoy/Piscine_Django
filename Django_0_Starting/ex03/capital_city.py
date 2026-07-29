import sys


def find_state(capital: str) -> str:
    """Find the str on twice dictionnary"""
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
    state_code = None
    for key, value in states.items():
        if capital == key:
            state_code = value
    if state_code is None:
        return "None"
    for key, value in capital_cities.items():
        if state_code == key:
            return value
    return "None"


def main():
    """Entrypoint of my programm"""
    if (len(sys.argv) != 2):
        sys.exit()

    capital = sys.argv[1]
    state = find_state(capital)
    if state != "None":
        print(state)
    else:
        print("Unknown capital city")


if __name__ == "__main__":
    main()
