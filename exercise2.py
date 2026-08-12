names = []
scores = []

while True:
    name = input("Enter student name: ")
    if name.lower() == "done":
        break

    score = float(input("Enter score: "))
    names.append(name)
    scores.append(score)

average = sum(scores) / len(scores)

def get_grade(score):
    if score >= 70:
        return "A"
    elif score >= 60:
        return "B"
    elif score >= 50:
        return "C"
    else:
        return "F"


print("\nStudent Grade Report")
print("-" * 30)

highest = max(scores)
lowest = min(scores)

for i in range(len(names)):
    grade = get_grade(scores[i])
    extra = ""
    if scores[i] == highest:
        extra = " (Highest grade)"
    elif scores[i] == lowest:
        extra = " (Lowest grade)"

    print(f"{i+1}. {names[i]} - {scores[i]} - {grade}{extra}")

print(f"\nClass Average: {average:.2f}")


with open("grade_book.txt", "w") as sg:
    for i in range(len(names)):
        sg.write(f"{names[i]} - {scores[i]} - {get_grade(scores[i])}\n")
    sg.write(f"\nAverage: {average:.2f}")