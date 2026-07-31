import sys


def get_element_category(number: int) -> str:
    """Return the CSS category of an element."""
    alkali_metals = {3, 11, 19, 37, 55, 87}
    alkaline_earth_metals = {4, 12, 20, 38, 56, 88}
    halogens = {9, 17, 35, 53, 85, 117}
    noble_gases = {2, 10, 18, 36, 54, 86, 118}
    metalloids = {5, 14, 32, 33, 51, 52}
    nonmetals = {1, 6, 7, 8, 15, 16, 34}

    if number in alkali_metals:
        return "alkali-metal"

    if number in alkaline_earth_metals:
        return "alkaline-earth-metal"

    if number in halogens:
        return "halogen"

    if number in noble_gases:
        return "noble-gas"

    if number in metalloids:
        return "metalloid"

    if number in nonmetals:
        return "nonmetal"

    if 57 <= number <= 71:
        return "lanthanide"

    if 89 <= number <= 103:
        return "actinide"

    if (
        21 <= number <= 30
        or 39 <= number <= 48
        or 72 <= number <= 80
        or 104 <= number <= 112
    ):
        return "transition-metal"

    return "post-transition-metal"


def parse_element(line: str) -> dict:
    """ Transfor one line in an element dictionnary"""
    name, properties = line.split("=", 1)

    element = {
        "name": name.strip()
    }
    propertie_list = properties.split(",")
    for propertie_text in propertie_list:
        key, value = propertie_text.split(":", 1)
        key = key.strip()
        value = value.strip()
        element[key] = value
    return (element)


def write_element(file, element: dict):
    """Write one chemical element as an HTML cell."""
    number = int(element["number"])
    category = get_element_category(number)
    electron_layers = element["electron"].split()
    electron_total = sum(int(value) for value in electron_layers)
    molar = element["molar"]
    symbol = element["small"]
    name = element["name"]
    file.write(f'            <td class="element {category}"'f'data-number="{number}">\n')
    file.write('                <ul class="element-info">\n')
    file.write(f'                    <li class="atomic-number">'f'{number}</li>\n')
    file.write(f'                    <li class="electron">'f'{electron_total} electrons</li>\n')
    file.write(f'                    <li class="molar">'f'{molar}</li>\n')
    file.write(f'                    <li class="symbol">'f'{symbol}</li>\n')
    file.write("                </ul>\n")
    file.write(f'                <h4 class="element-name">'f'{name}</h4>\n')
    file.write("            </td>\n")


def create_html(periodic_table: list):
    """Create the periodic table HTML file."""
    with open("periodic_table.html", "w", encoding="utf-8") as file:
        file.write("<!DOCTYPE html>\n")
        file.write('<html lang="en">\n')
        file.write("<head>\n")
        file.write('    <meta charset="UTF-8">\n')
        file.write('    <meta name="viewport" ''content="width=device-width, initial-scale=1.0">\n')
        file.write("    <title>Periodic Table</title>\n")
        file.write('    <link rel="stylesheet" href="periodic_table.css">\n')
        file.write("</head>\n")
        file.write("<body>\n")
        file.write("    <h1>Periodic Table of Elements</h1>\n")
        file.write("    <table>\n")
        file.write("        <tr>\n")
        previous_postion = -1
        column = 0
        i = 0
        while i < len(periodic_table):
            element = periodic_table[i]
            position = int(element["position"])
            if position <= previous_postion:
                file.write("        </tr>\n")
                file.write("        <tr>\n")
                column = 0
            while column < position:
                file.write('            <td class="empty"></td>\n')
                column += 1
            write_element(file, element)
            column += 1
            previous_postion = position
            i += 1
        file.write("        </tr>\n")
        file.write("    </table>\n")
        file.write("</body>\n")
        file.write("</html>\n")


def main():
    """Entry point of my prgm"""
    if (len(sys.argv) != 2):
        sys.exit()
    periodic_table = []
    with open(sys.argv[1], "r", encoding="utf-8") as file:
        for line in file:
            periodic_table.append(parse_element(line))
    create_html(periodic_table)


if __name__ == "__main__":
    main()
