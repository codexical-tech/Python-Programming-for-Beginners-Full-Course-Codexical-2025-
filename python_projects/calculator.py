def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b==0:
        print('Error! number is not divisible by zero')
    return a/b

num1 = int(input('Enter the first no :'))
num2 = int(input('Enter the second  no :'))  
for i in range (100):
    print ('Calculator Menue')
    print('Enter 1 for addition')
    print('Enter 2 for subtraction')
    print('Enter 3 for multiplication')
    print('enter 4 for division ')
    print('enter 5 to exit')
    choice = int(input('Enter your choice (1,2,3,4,5):'))
    if choice == 1:
        print('addition is :',add(num1, num2))
    elif choice == 2:
        print('subtraction is :',sub(num1, num2))
    elif choice == 3:
        print('multiplication is :',mul(num1 ,num2))
    elif choice == 4:
        print('division is :',div(num1 ,num2))
    elif choice == 5:
        print('Exit')
        break
    else:
        print('Invalid input!')
    
