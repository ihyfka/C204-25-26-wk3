fruits = ["pineapple", "banana", "orange", "mango", "watermelon"]
votes = {fruit: 0 for fruit in fruits}

print("Vote for a fruit:", fruits)

while True:
    choice = input("Enter vote: ").lower()
    if choice == "done":
        break

    if choice in votes:
        votes[choice] += 1
    else:
        print("Invalid choice")

print("\nResults:")
for fruit, count in votes.items():
    print(f"{fruit.capitalize()}: {count}")