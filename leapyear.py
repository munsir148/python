current_year = 2026

final_year = int(input("Enter the final year: "))

for year in range(current_year, final_year + 1):

    if year % 400 == 0:
        print(year)

    elif year % 100 == 0:
        continue

    elif year % 4 == 0:
        print(year)
