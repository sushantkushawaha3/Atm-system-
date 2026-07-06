"""Create a counter program that keeps track of a number using a global variable.
Your program should have a menu with the following options:

Increment the counter by 1
Decrement the counter by 1
Reset the counter to 0
Show the current counter value
Exit the program"""


counter = 0



def increment_counter():
    global counter 
    increment = 1
    counter += 1
    print(f'the counter increased by {increment} and current value is {counter }')

def decrement_counter():
    global counter
    decrement = 1
    counter -= 1 
    print(f'the counter decreased by {decrement} and current value is {counter } ')


def reset_counter():
    global counter 
    counter = 0 
    print(f'counter reset to 0 ')

def  show_counter():
    print(f"current counter is",counter)


def exit():
    print(f"thanks for exitting !!!",counter)



print(f'welcome !!! enter your choice ')

def main ():
      
    while True:
        print('''

       "welcome to counter choice ":
          1.increment counter
          2.decrement  counter
          3.reset counter
          4.show counter
          5.exit

        ''')
        choice = int(input('enter choice: '))


        if choice == 1:
            increment_counter()
        elif choice == 2:
            decrement_counter()
        elif choice ==3 :
            reset_counter
        elif choice == 4:
            show_counter    
        elif choice == 5:
            print('thanks for exit !!! your are exitting ')
            break
            
    
main()    




















