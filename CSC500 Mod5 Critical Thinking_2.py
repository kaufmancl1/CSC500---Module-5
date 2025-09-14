# Award points only for specified book counts.
# Other numbers (e.g., odd numbers) earn 0 points.

book_total = int(input("Enter number of books:"))

if book_total == 0:
    points = 0
elif book_total == 2:
    points = 5
elif book_total == 4:
    points = 15
elif book_total == 6:
    points = 30
elif book_total >= 8:
    points = 60
else:
    points = 0
print(f"{points} Points")
