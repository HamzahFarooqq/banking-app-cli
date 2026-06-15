from database import connect
from decimal import Decimal


class Account:
    def __init__(self, account_no, account_holder, account_type ,balance, password):
        self.account_no = account_no
        self.account_holder = account_holder
        self.account_type = account_type
        self.balance = balance
        self.password = password

        isTableExist()
            
  

    def __gt__(self, other):
        return self.balance > other.balance

    def __eq__(self, other):
        return self.balance == other.balance

    def __lt__(self, other):
        return self.balance < other.balance
    



    def withdraw(self, withdraw_amount):  
        withdraw_amount = Decimal(withdraw_amount)      

        if withdraw_amount > self.balance:
            print('The withdraw amount is greater than your balance.')
            return False
        
        self.balance = self.balance - withdraw_amount

        conn = connect()
        cursor = conn.cursor()
        cursor.execute(f"update accounts set balance='{self.balance}' where account_no={self.account_no}")
        conn.commit()
        cursor.close()
        conn.close()

        print("Withdrawal successful")
        print("Remaining balance:", self.balance)

        

    def deposit(self, deposit_amount):  
        deposit_amount = Decimal(deposit_amount)                    
        self.balance = self.balance + deposit_amount

        conn = connect()
        cursor = conn.cursor()
        cursor.execute(f"update accounts set balance={self.balance} where account_no={self.account_no}")
        conn.commit()
        cursor.close()
        conn.close()

        print("Deposit successful")
        print("balance:", self.balance)


    def transfer_money(self, transfer_id, transfer_amount):            
        conn = connect()
        cursor = conn.cursor()
        # get transfer person data 
        cursor.execute(f"select * from accounts where account_no={transfer_id}")
        account2 = cursor.fetchone()
        if not account2:
            return None
        
        account2_pass = account2[4]
        account2_obj =  get_account(transfer_id, account2_pass)
        account2_obj.balance = account2_obj.balance + transfer_amount

        cursor.execute(f"update accounts set balance={account2_obj.balance} where account_no={transfer_id}")

        self.balance = self.balance - transfer_amount
        cursor.execute(f"update accounts set balance={self.balance} where account_no={self.account_no}")        
        conn.commit()
        cursor.close()
        conn.close()
                
        print("after transfer your balance:", self.balance)
        return True


    def print_account_details(self):
        print('account_no: ', self.account_no)
        print('account_holder: ', self.account_holder)
        print('account_type: ', self.account_type)
        print('balance: ', self.balance)
        
        
    def reset_password(self, new_password):
        conn = connect()
        cursor = conn.cursor()
        cursor.execute(f"update accounts set password='{new_password}' where account_no={self.account_no} ")
        conn.commit()
        cursor.close()
        conn.close()
        print("Password Reset successfully.")


    






# account_no, account_holder, account_type ,balance, password
def create_account(name,acc_type, balance, password):  
    conn = connect()         
    cursor = conn.cursor()   
    cursor.execute(f"insert into accounts (account_holder, account_type, balance, password) values ('{name}', '{acc_type}', {balance}, '{password}')")
    conn.commit()
    cursor.close()
    conn.close()
    return True
        


def login_account(name, password):
    conn = connect()         
    cursor = conn.cursor()   
    cursor.execute(f"select * from accounts where account_holder='{name}' and password='{password}'")
    row = cursor.fetchone()
    
    if not row:
        return False
    else:
        return Account(row[0], row[1], row[2], row[3], row[4])
        # return True




def get_account(acc_no, pwd):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM accounts
        WHERE account_no=%s
        AND password=%s
        """,
        (acc_no, pwd)
    )

    row = cursor.fetchone()    

    if not row:
        return None
    
    return Account(row[0], row[1], row[2], row[3], row[4])





def isTableExist():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(
        """
            CREATE TABLE IF NOT EXISTS accounts (
                account_no SERIAL PRIMARY KEY,
                account_holder VARCHAR(100) UNIQUE,
                account_type VARCHAR(50),
                balance  NUMERIC (15,2),
                password VARCHAR(100)
            );
        """
    )
    conn.commit()
    cursor.close()
    conn.close()