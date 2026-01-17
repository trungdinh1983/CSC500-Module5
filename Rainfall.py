# Part 1: Rainfall Calculator Program
# This program calculates average rainfall

# Step 1: Ask the user how many years of data they want to enter
number_of_years = int(input("Enter the number of years: "))

# Step 2: Create a variable to keep track of total rainfall
# We start at 0 and will add to it as we go
total_rainfall = 0

# Step 3: Create a variable to count total months
# Calculate this (years * 12), count manually for clear logic

total_months = 0

# Step 4: Outer loop - goes through each year
# range(1, number_of_years + 1) gives us 1, 2, 3, etc.
for year in range(1, number_of_years + 1):

    # Print which year we are collecting data for
    print()  # Blank line for readability
    print("Year", year, ":")
    print("-" * 20)  # Print a line of dashes for visual separation

    # Step 5: Inner loop - goes through each month (1 to 12)
    for month in range(1, 13):

        # Ask user for rainfall for this month
        rainfall = float(input("Enter rainfall for month " + str(month) + ": "))

        # Add this month's rainfall to our running total
        total_rainfall = total_rainfall + rainfall

        # Add 1 to our month counter
        total_months = total_months + 1

# Step 6: Calculate the average rainfall per month
# Average = Total divided by Number of items
average_rainfall = total_rainfall / total_months

# Step 7: Display the results
print()  # Blank line for readability
print("=" * 40)  # Print a line of equal signs
print("RAINFALL STATISTICS")
print("=" * 40)
print("Number of months:", total_months)
print("Total inches of rainfall:", total_rainfall)
print("Average rainfall per month:", round(average_rainfall, 2), "inches")
