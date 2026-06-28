marks = [85, 90, 78, 92]
def sum_marks():
    total=0
    for i in marks:
        total+=i
    return total
print("Total marks:", sum_marks())
def average():
    avg = sum() / len(marks)
    return avg
print("Average marks:", average())
def highest():
    high = max(marks)
    return high
print("Highest marks:", highest())
def lowest():
    low = min(marks)
    return low
print("Lowest marks:", lowest())