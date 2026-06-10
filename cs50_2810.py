# https://www.youtube.com/watch?v=nLRL_NcnK-4
# 5.34
# Ask user for their name
name = input("What's your name? ")

# Could be combined together as well 
# str.strip().capitalize().title()
# Remove whitesapce from str
name = name.strip()

# Capitalize user's name
name = name.capitalize()

# Tile 
name = name.title()

# Say hello to user
print("hello, ", end="")
print(name)
print("hello,", name)
print("hello, \"friends\"")
print(f"hello, {name}")

firstName, lastName = name.split()
print(f"(split) hello, {firstName}")

xi = int(input("What's xi? "))
yi = int(input("What's yi? ")) 
print(f"(int) {xi + yi}")

xf = float(input("What's xf? "))
yf = float(input("What's yf? ")) 
print(f"(float) {xf + yf}")
z = round(xf+yf);
print("round()",  f"{z:,}")

# Stopped at 2:46 // at function
# https://www.youtube.com/watch?v=jl2oaJ2Zklw&list=PLTgRMOcmRb3Od49bDoqRMl-C4h5-LTkiU

# https://www.youtube.com/watch?v=a8bRSQvijvU
# PreToAbove: 

