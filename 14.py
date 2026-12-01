color_list1 = input("Enter colors for list 1: ").split(",")
color_list2 = input("Enter colors for list 2: ").split(",")

for color in color_list1:
    if color.strip() not in [c.strip() for c in color_list2]:
        print(color.strip())

