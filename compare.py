x = int(input("what's x? "))
y = int(input("what's y? "))

if x < y:
    print("x is less than y")
elif x > y:
    print("x is greater than y")
elif x == y:
    print("x is equal to y")

if x < y or x > y:
    print("[or] x is not equal to y")
else:
    print("[or] x is equal to y")


if x != y:
    print("[!=] x is not equal to y")
else:
    print("[!=] x is equal to y")


name = input("What's your name? ")

match name:
    case "Aashi":
        print("1 left on floor 1")
    case _:
        print("No room allocated yet to", name)
