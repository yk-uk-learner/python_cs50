
import random
import statistics
import sys

coin =random.choice(["tails","heads"])
print(coin)
print(random.randint(1,20))
cards = ["jack", "queen", "king", "joker"]
random.shuffle(cards)
print(cards)

mean_value = statistics.mean([100, 90, 70, 91, 45, 98])
print(mean_value)

print(f"Hello, my name is {sys.argv}")