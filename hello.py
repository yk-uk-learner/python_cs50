def main():
    name = input("What's your name? ")
    hello(name)


def hello(to="world"):
    print("hello, ", to)

# calling main function towards end of file
main()