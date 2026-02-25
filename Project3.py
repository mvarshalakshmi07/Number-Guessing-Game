print("Think of a number between 1 and 10")

low = 1
high = 10
score = 10   

while low <= high:
    guess = (low + high) // 2
    print("Is your number is", guess, "?")
    
    answer = input("Enter h/l/c: ")

    if answer == 'c':
        print("Correct! The number is", guess)
        print("Final Score:", score)
        break

    elif answer == 'h':
        low = guess + 1
        score -= 1

    elif answer == 'l':
        high = guess - 1
        score -= 1

    else:
        print("Invalid input")

if score <= 0:
    print("Score reached 0!")