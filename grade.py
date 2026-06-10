def main():
    # ask student to enter their score, and covert into int as well
    score = round(float(input("what's your score? ")),0)

    if score >= 90 and score <= 100:
        print("Grade: A")
    elif score >= 80 and score < 90:
        print("Grade: B")
    elif score >= 70 and score < 80:
        print("Grade: C")
    elif score >= 60 and score < 70:
        print("Grade: D")
    elif score >= 50 and score < 60:
        print("Grade: E")
    elif score >= 0 and score < 50:
        print("Grade: F")
    else:
        print("provide a valid score between 0 to 100")

    print("is your score even? ", is_even(score))

def is_even(n):
    return n % 2 == 0

main()