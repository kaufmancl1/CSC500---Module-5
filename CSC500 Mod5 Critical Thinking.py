num_years = int(input("Enter number of years \n"))
total_rainfall = 0.0
total_months = 0

for year in range(1, num_years + 1):
    for month in range(1, 13):
        print(f"Year {year} - Month {month}")
        rainfall = float(input("Enter rainfall amount: "))
        total_rainfall = total_rainfall + rainfall
        total_months +=1

average_rainfall = total_rainfall / total_months

print(f"Total months: {total_months}")
print(f"Total rainfall: {total_rainfall:.2f} inches")
print(f"Average rainfall: {average_rainfall:.2f} inches")