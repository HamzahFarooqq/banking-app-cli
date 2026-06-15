from banking import create_account, get_account, login_account
from database import connect
from decimal import Decimal

class BankingCli:
    def __init__(self):
        self.show_welcome = True
        self.is_login = False
        self.u_id = None
        self.u_password = None
        self.ask = False


    def welcome(self):
        while self.show_welcome == True:
            print('WELCOME TO OUR BANKING APP !')
            print('1, To Sign up')
            print('2, To Login')

            welcome_input = input('choose the given option: ')

            if welcome_input == '1':
                name = input('enter your name: ')
                if not name:
                    print('enter valid input')
                    continue
                acc_type = input('enter account type (saving / current): ')
                if not acc_type:
                    print('enter valid input')
                    continue

                if acc_type == 'saving':
                    pass
                elif acc_type == 'current':
                    pass
                else:
                    print('wrong account type')
                    continue

                balance = input('enter balance: ')
                if not balance:
                    print('enter valid input')
                    continue
                
                balance = Decimal(balance)
                if balance <=0:
                    print('enter valid balance amount')
                    continue
                
                
                password = input('enter password: ')
                if not password:
                    print('enter valid input')
                    continue


                result = create_account(name, acc_type, balance, password)
                if result:
                    print('ACCOUNT CREATED SUCCESSFULLY !')
                else:
                    print('ERROR: ACCOUNT NOT CREATED !')
            

            elif welcome_input == '2':
                name = input('enter your name: ')
                if not name:
                    print('enter valid input')
                    continue

                password = input('enter password: ')
                if not password:
                    print('enter valid input')
                    continue

                result = login_account(name, password)
                if result:
                    self.is_login = True
                    self.u_id = result.account_no
                    self.u_password = result.password
                    # self.welcome = False
                    print('Login Successfully.')
                else:
                    self.is_login = False
                    print('wrong credentials.')


            else:
                print('invalid input !')



            while self.is_login == True:
            
                print('1, CHECK BALANCE')
                print('2, DRAW MONEY')
                print('3, DEPOSIT')
                print('4, COMPARE ACCOUNTS')
                print('5, PRINT CUSTOMER DETAILS')
                print('6, PASSWORD RESET')
                print('7, TRANSFER MONEY')
                print('8, LOGOUT')

                user_input = input('CHOOSE THE GIVEN OPTIONS: ')
        

                # check balance 
                if user_input == '1':                    
                    account = get_account(self.u_id, self.u_password)               
                    if account:
                        print(f'BALANCE: {account.balance}')
                    else:
                        print('something wrong.')


                # draw money 
                elif user_input == '2':                    
                    withdraw_amount = input('withdraw amount: ') 
                    if not withdraw_amount:
                        print('enter valid input')
                        continue

                    withdraw_amount = Decimal(withdraw_amount)

                    if withdraw_amount <= 0:
                        print('enter a valid amount')
                        continue

                    account = get_account(self.u_id, self.u_password)

                    if account:
                        account.withdraw(withdraw_amount)
                    else:
                        print('something wrong')


                # deposit 
                elif user_input == '3':                    
                    deposit_amount = input('deposit amount: ') 
                    if not deposit_amount:
                        print('enter valid input')
                        continue

                    deposit_amount = Decimal(deposit_amount)

                    if deposit_amount <= 0:
                        print('enter a valid amount')
                        continue

                    account = get_account(self.u_id, self.u_password)

                    if account:
                        account.deposit(deposit_amount)
                    else:
                        print('something wrong')


                #  compare    
                elif user_input == '4':                                        
                    account = get_account(self.u_id, self.u_password)

                    if account:
                        sec_acc_no = input('enter your 2nd account no: ')
                        if not sec_acc_no:
                            print('enter valid input')
                            continue                        
                        
                        if not sec_acc_no.isdigit():
                            print('Enter whole numbers only')
                            continue

                        sec_acc_no = int(sec_acc_no)
                        if sec_acc_no <= 0:
                            print('enter a valid amount')
                            continue

                        sec_password = input('enter your 2nd account password: ') 
                        if not sec_password:
                            print('enter valid input')
                            continue      

                        sec_account = get_account(sec_acc_no, sec_password)

                        if sec_account:
                            if account > sec_account:
                                print("First account has larger balance")
                            elif account < sec_account:
                                print("Second account has larger balance")
                            else:
                                print("Both accounts have equal balance")

                        else:
                            print('wrong credentials!!')

                    else:
                        print('wrong credentials!!')



                # print details 
                elif user_input == '5':                                    
                    account = get_account(self.u_id, self.u_password)
                    if account:
                        account.print_account_details()
                    else:
                        print('something wrong')

                # pass reset 
                elif user_input == '6':                                   
                    account = get_account(self.u_id, self.u_password)
                    if account:
                        new_password = input('enter new password: ')  
                        if not new_password:
                            print('enter valid input.')
                            continue

                        self.u_password = new_password  
                        account.reset_password(new_password)
                    else:
                        print('something wrong')

                

                # transfer 
                elif user_input == '7':
                    account = get_account(self.u_id, self.u_password)
                    if account:
                        transfer_id = input('enter transfer person account id: ')  
                        if not transfer_id:
                            print('enter valid input.')
                            continue

                        if not transfer_id.isdigit():
                            print('Enter whole numbers only')
                            continue

                        transfer_id = int(transfer_id)
                        if transfer_id == self.u_id:
                            print('you cannot transfer money to the same account')
                            continue
                        
                        transfer_amount = input('enter transfer amount: ')  
                        if not transfer_amount:
                            print('enter valid input.')
                            continue

                        transfer_amount = Decimal(transfer_amount)
                        if transfer_amount <=0:
                            print('enter valid input.')
                            continue
                        if transfer_amount > account.balance:
                            print('The transfer amount is greater than your balance.')
                            continue

                        result = account.transfer_money(transfer_id, transfer_amount)
                        if result:
                            print('transfer complete')
                        else:
                            print('not transfered')

                    else:
                        print('something wrong')


                # exit 
                elif user_input == '8':
                    self.is_login = False
                    print('Thank You.')

                else:
                    print('invalid input !')

            
            # else:
            #     print('Thank You.')








    
    # def run(self):
    #     while self.ask == True:
            
    #         print('1, CHECK BALANCE')
    #         print('2, DRAW MONEY')
    #         print('3, DEPOSIT')
    #         print('4, COMPARE ACCOUNTS')
    #         print('5, PRINT CUSTOMER DETAILS')
    #         print('6, PASSWORD RESET')
    #         # print('7, CREATE ACCOUNT')
    #         print('7, EXIT')

    #         user_input = input('CHOOSE THE GIVEN OPTIONS: ')
      

    #         if user_input == '1':
    #             acc_no = input('enter account no: ')
    #             password = input('enter password: ') 
    #             account = get_account(acc_no, password)               

    #             if account:
    #                 print(f'BALANCE: {account.balance}')
    #             else:
    #                 print('wrong credentials!!')


                
    #         elif user_input == '2':
    #             acc_no = input('enter account no: ')
    #             password = input('enter password: ') 
    #             withdraw_amount = input('withdraw amount: ') 
    #             withdraw_amount = int(withdraw_amount)

    #             if withdraw_amount <= 0:
    #                 print('enter a valid amount')
    #                 continue

    #             account = get_account(acc_no, password)

    #             if account:
    #                 account.withdraw(withdraw_amount)
    #             else:
    #                 print('wrong credentials!!')


    #         elif user_input == '3':
    #             acc_no = input('enter account no: ')
    #             password = input('enter password: ') 
    #             deposit_amount = input('deposit amount: ') 
    #             deposit_amount = int(deposit_amount)

    #             if deposit_amount <= 0:
    #                 print('enter a valid amount')
    #                 continue

    #             account = get_account(acc_no, password)

    #             if account:
    #                 account.deposit(deposit_amount)
    #             else:
    #                 print('wrong credentials!!')

                
    #         elif user_input == '4':
    #             acc_no = input('enter 1st account no: ')
    #             password = input('enter 1st account password: ')                 
    #             account = get_account(acc_no, password)

    #             if account:
    #                 sec_acc_no = input('enter 2nd account no: ')
    #                 sec_password = input('enter 2nd account password: ')                 
    #                 sec_account = get_account(sec_acc_no, sec_password)

    #                 if sec_account:
    #                     if account > sec_account:
    #                         print("First account has larger balance")
    #                     elif account < sec_account:
    #                         print("Second account has larger balance")
    #                     else:
    #                         print("Both accounts have equal balance")

    #                 else:
    #                     print('wrong credentials!!')

    #             else:
    #                 print('wrong credentials!!')



    #         elif user_input == '5':
    #             acc_no = input('enter account no: ')
    #             password = input('enter password: ')                 
    #             account = get_account(acc_no, password)

    #             if account:
    #                 account.print_account_details()
    #             else:
    #                 print('wrong credentials!!')


    #         elif user_input == '6':
    #             acc_no = input('enter account no: ')
    #             password = input('enter password: ')                 
    #             account = get_account(acc_no, password)

    #             if account:
    #                 new_password = input('enter new password: ')    
    #                 account.reset_password(new_password)
    #             else:
    #                 print('wrong credentials!!')
            

    #         elif user_input == '7':
    #             self.ask = False
    #         else:
    #             print('invalid input !')

        
    #     else:
    #         print('Thank You.')

    
    









cli = BankingCli()
cli.welcome()





