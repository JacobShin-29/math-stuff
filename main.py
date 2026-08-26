def average_value(a,b,c):
    average_value = (int(a)+int(b)+int(c)) / 3
    print("The average value is " + str(average_value)+"\n")

def highest(a,b):
    if a > b:
        highest_num = a
    else:
        highest_num = b
    print("The highest number entered is "+str(highest_num)+"\n")
    
def multiply(a,b):
    multiply = int(a) * int(b)
    print(a + " times " + b + " is " + str(multiply)+"\n")
    
def lowest(a,b,c):
    if a < b and a < c:
        lowest_num = a
    elif b < a and b < c:
        lowest_num = b
    else:
        lowest_num = c
    print("The lowest number entered is " + str(lowest_num)+"\n")

num1 = input("Enter a number: ")
num2 = input("Enter another number: ")
num3 = input("Enter another number: ")

average_value(num1,num2,num3)

num_1 = input("Enter a number: ")
num_2 = input("Enter another number: ")

highest(num_1,num_2)

numb1 = input("Enter a number: ")
numb2 = input("Enter another number: ")

multiply(numb1,numb2)

numb_1 = input("Enter a number: ")
numb_2 = input("Enter another number: ")
numb_3 = input("Enter another number: ")
lowest(numb_1,numb_2,numb_3)
