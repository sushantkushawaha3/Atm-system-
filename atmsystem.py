# ATM task by using loops and functions

balance = 100000
def deposit_money():
    global balance
    amount =int(input('enter to deposit: '))
    if amount > 0:
        balance += amount
        print(f'you deposited amount rs {amount} and current balance is rs {balance}')

def withdraw_money():
    global balance 
    amount = int(input('enter the withdraw amount '))   
    if amount < 0:
        print('withdrawn amount cannot be negative')  
    elif amount <= balance :
        balance -= amount
        print(f'your withdraw amount is rs {amount} and your remaining balance is {balance} ')   
    else:
        print('insuccifient Balance')
    
def account_info(name,account_no):
    global balance
    print(f'Name: {name}')
    print(f'AccountNo: {account_no}')
    print(f'your balance is rs.{balance}')


print('Welcome!!!!Enter Your Details: ')
name = input('enter name: ')
account_no = int(input('enter account no: '))
while True:
    print('''

       "welcome to peoples Bank":
          1.Deposit Money
          2.Withdraw Money
          3.Account info
          4.Exit

    ''')
    
    choice = int(input('enter choice: '))

    if choice == 1:
        deposit_money()
    elif choice == 2:
        withdraw_money()
    elif choice ==3 :

        account_info(name,account_no)
    elif choice == 4 :
        print('Thankyou for visiting Bank')
        break           
