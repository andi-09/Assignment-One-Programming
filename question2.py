try:
    score1 = float(input("Enter first score: "))
    score2 = float(input("Enter second score: "))
    score3 = float(input("Enter third score: "))
    average = (score1 + score2 + score3) / 3
    print("scores: ", score1, score2, score3)
    print("Average score: ", average)
except ValueError:
    print("Invalid input. Please enter a valid number.")
    