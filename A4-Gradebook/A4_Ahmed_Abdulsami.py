# Abdulsami Ahmed
# 09/21/2026
# This code is a gradebook program that allows you to input a student's name and their scores, and then calculates the average, highest score, number of scores above average, and sorts the scores from highest to lowest. If the student is not found in the gradebook, it gives you the option to add them along with their scores.
gradebook = { "Maria": [88, 92, 79],  "Ahmed": [95, 87, 91],"John": [76, 84, 90],}
name = input("Enter a student's name: ")

if name in gradebook:
    scores = gradebook[name]
    average = sum(scores) / len(scores)
    highest = max(scores)
    above_count = 0
    for s in scores:
        if s > average:
            above_count = above_count + 1
    sorted_scores = sorted(scores, reverse=True)
    print(name, ":", scores)
    print("Average:", round(average, 2))
    print("Highest:", highest)
    print("Scores above average:", above_count)
    print("Sorted (highest to lowest):", sorted_scores)
else:
    print(name, "was not found.")
    choice = input("Would you like to add this student? (Y/N): ")
    if choice.upper() == "Y":
        raw_scores = input("Enter scores separated by commas: ")
        scores = [int(s) for s in raw_scores.split(",")]
        # This line above takes the input of scores as a string, splits it by commas, and converts each score to an integer to create a list of scores.
        gradebook[name] = scores
        print(name, "added!")
        average = sum(scores) / len(scores)
        highest = max(scores)
        above_count = 0
        for s in scores:
            if s > average:
                above_count = above_count + 1
        sorted_scores = sorted(scores, reverse=True)

        print(name, ":", scores)
        print("Average:", round(average, 2))
        print("Highest:", highest)
        print("Scores above average:", above_count)
        print("Sorted (highest to lowest):", sorted_scores)

