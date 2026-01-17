# Part 2: CSU Global Bookstore Book Club

# Step 1: Ask the user how many books they purchased
books_purchased = int(input("Enter the number of books purchased this month: "))

# Step 2: Create a variable to store the points earned
# We will assign the correct value based on the rules
points = 0

# Step 3: Use if-elif-else to determine points based on books purchased
# We check from highest to lowest number of books

# Check if they purchased 8 or more books
if books_purchased >= 8:
    points = 60

# Check if they purchased 6 books
elif books_purchased >= 6:
    points = 30

# Check if they purchased 4 books
elif books_purchased >= 4:
    points = 15

# Check if they purchased 2 books
elif books_purchased >= 2:
    points = 5

# If they purchased 0 or 1 books, they get 0 points
else:
    points = 0

# Step 4: Display the results to the user
print()  # Blank line for readability
print("=" * 35)
print("BOOK CLUB POINTS SUMMARY")
print("=" * 35)
print("Books purchased:", books_purchased)
print("Points earned:", points)
