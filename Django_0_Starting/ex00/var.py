
def my_var():
    word = "has a type"
    x = 42
    print(f"{x} {word} {type(x)}")
    x = "42"
    print(f"{x} {word} {type(x)}")
    x = "quarante-deux"
    print(f"{x} {word} {type(x)}")
    x = 42.0
    print(f"{x} {word} {type(x)}")
    x = True
    print(f"{x} {word} {type(x)}")
    x = [42]
    print(f"{x} {word} {type(x)}")
    x = {
        42:42
    }
    print(f"{x} {word} {type(x)}")
    x = (42,)
    print(f"{x} {word} {type(x)}")
    x = set()
    print(f"{x} {word} {type(x)}")

if __name__ == '__main__':
    my_var()