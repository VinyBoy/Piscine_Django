
DEFAULT_NAME = "My name? I'm nobody, an intern, I have no name."

class Intern:
    class Coffee:
        def __str__(self):
            return "This is the worst coffee you ever tasted."

    def __init__(self, name=DEFAULT_NAME):
        self.name = name

    def __str__(self):
        return self.name

    def work(self):
        raise Exception("I'm just an intern, I can't do that...")

    def make_coffee(self):
        return Intern.Coffee()




def	main():
    """Entrypoint of my pgrm"""
    Unknowm = Intern()
    mark = Intern("Mark")

    print(mark)
    print(Unknowm)

    coffee = mark.make_coffee()
    print(coffee)


if __name__ == "__main__":
    main()