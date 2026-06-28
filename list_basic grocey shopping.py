list=[]
print("Enter the items you want to buy (type 'done' when finished):")
while True:
    choice=input("Do you want to add an item to the list? (yes/no): ")
    if choice.lower()=="no":
        break
    elif choice.lower()=="yes":
        item=input("Enter an item: ")
    if item.lower()=="done":
        break
    list.append(item)
while True:
    remove_choice=input("Do you want to remove an item from the list? (yes/no): ")
    if remove_choice.lower()=="no":
        break
    elif remove_choice.lower()=="yes":
        remove_item=input("enter the item u want to remove:")
        if remove_item in list:
            list.remove(remove_item)
            print(f"{remove_item} has been removed from the list.")
        else:
            print(f"{remove_item} is not in the list.")
print("Your shopping list:")
for item in list:
    print("- " + item)
print(len(list))
item=input("Enter item to search in list: ")
if item in list:
    print(f"{item} is in the list.")
else:
    print(f"{item} is not in the list.")
print()
list.sort()
print("Sorted shopping list:")
print(list)
print()
for i,items in enumerate(list):
    print(f"{i+1}. {items}")