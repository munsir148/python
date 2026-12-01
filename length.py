list1 = list(map(int, input("Enter the first list: ").split()))
list2 = list(map(int, input("Enter the second list: ").split()))
if len(list1) == len(list2):
    print("Both lists have the same length.")
else:
    print("Both lists have different lengths.")
    
if sum(list1) == sum(list2):
    print("Both lists have the same sum.")
else:
    print("Both lists have different sums.")

if set(list1) & set(list2):
    print("Common values:", set(list1) & set(list2))
else:
    print("No common values.")
