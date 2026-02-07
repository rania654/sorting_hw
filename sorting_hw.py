numbers = [3,6,9,7,1]
user = input("Do you want bubble sort, insertion sort or merge sort to sort this list of numbers: 3,6,9,7,1 ")


def bubble_sort(numbers,n):
    running = False
    for i in range(n-1):
        if numbers[i+1] < numbers[i]:
            numbers[i],numbers[i+1] = numbers[i+1],numbers[i]
            running = True
    if running == True:
        bubble_sort(numbers, n-1)
    else:
        return
    

def insersion_sort(numbers, i):
    if i == len(numbers):
        return 
    sort = numbers[i]
    j = i - 1
    while j >= 0 and numbers[j] > sort:
        numbers[j+1] = numbers[j]
        j = j - 1
    numbers[j+1] = sort
    insersion_sort(numbers, i+1)


if user == "bubble sort":
    bubble_sort(numbers,len(numbers))
    print(numbers)
    print("Thank you for participating!!!")
elif user == "insertion sort":
    insersion_sort(numbers,1)
    print(numbers) 
    print("Thank you for participating!!!")
else:
    pass

