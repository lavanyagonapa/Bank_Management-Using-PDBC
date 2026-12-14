import mysql.connector

class database:
    def __init__ (self):
        self.conn = mysql.connector.connect(
            user = "root",
            password = "Lavanya",
            database = "bank",
            host = "localhost"
        )
        self.csr = self.conn.cursor()

    def close(self):
        self.csr.close()
        self.conn.close()

    def commit(self):
        self.conn.commit()

    def rollback(self):
        self.conn.rollback()

db = database()
conn = db.conn
csr = db.csr

# query1 = """
#          create table accounts(acc_no int primary key auto_increment, username varchar(50) not null, 
#           phone varchar(56) not null, address varchar(300) not null, balance decimal(10,3) default 00.0,
#           create_date datetime default current_timestamp)
#    """
# csr.execute(query1)

# query2 = """ 
#          create table transactions (transaction_id int auto_increment primary key, acc_no int not null, 
#           transaction_type varchar(56) not null, amount decimal(12,4) not null, description varchar(90) not null, 
#           created_date datetime default current_timestamp, foreign key(acc_no) references accounts(acc_no)) auto_increment = 101;
#        """
# csr.execute(query2)
# conn.commit()

class bank:
    def __init__ (self):
        self.db = database()
        self.conn = self.db.conn
        self.csr = self.db.csr

    def create_account(self):
        try:
            user = input("enter a username:")
            phone = input("enter a phone number:")
            address = input("enter adress:")
            balance = float(input("enter balance:"))

            if balance <= 0:
                print("balance should be more than zero")
                return

            query = """
                       insert into accounts(username,phone,address,balance) values (%s,%s,%s,%s)
                    """
            self.csr.execute(query,(user,phone,address,balance))

            row = self.csr.lastrowid
            print("acc_no:",row)

            # acc_num = int(input("enter a acc_no:"))

            query =""" insert into transactions(acc_no,transaction_type,amount,description) values (%s,%s,%s,%s)"""
            self.csr.execute(query,(row,"deposit",balance,"initial amount"))

            self.conn.commit()
            print("account created successfully")
              
        except ValueError as e:
            print(e)
        except mysql.connector.Error as e:
            self.conn.rollback()
            print(e)

    def deposit(self):
        try:
            acc_num = int(input("enter a acc_no:"))
            bal = float(input("enter a amount to credit:"))

            if bal<=0:
                print("deposit amount should be greater than zero")
                return

            query = """ select * from accounts where acc_no = %s"""
            self.csr.execute(query,(acc_num,))
            row = self.csr.fetchone()

            if row == None:
                print("Account not found")
                return

            query = """update accounts set balance = balance + %s where acc_no = %s"""

            self.csr.execute(query,(bal,acc_num))

            query = """ insert into transactions(acc_no,transaction_type,amount,description) values (%s,%s,%s,%s)"""
            self.csr.execute(query,(acc_num,"deposited",bal,"credited"))

            print(f"{bal}/- amount credited")

            self.conn.commit()

            print("credited successfully")

        except ValueError as e:
            print(e)

        except mysql.connector.Error as e:
            self.conn.rollback()
            print(e)
    def withdraw(self):
        try:
            acc_num = int(input("enter an acc_no:"))
            amount = float(input("enter an amount to withdraw:"))

            if amount <= 0:
                print("withdraw amount should be greater than zero")
                return

            query = """select * from accounts where acc_no = %s"""
            self.csr.execute(query, (acc_num,))
            row = self.csr.fetchone()

            if row == None:
                print("account does not exist")
                return

            query = """ select balance from accounts where acc_no = %s"""
            self.csr.execute(query, (acc_num,))
            bal = self.csr.fetchone()

            if bal[0] < amount:
                print("insufficient balance")
                return  

            query = """update accounts set balance = balance - %s where acc_no = %s"""
            self.csr.execute(query, (amount, acc_num))

            query = """insert into transactions(acc_no,transaction_type,amount,description) values (%s,%s,%s,%s)"""

            self.csr.execute(query,(acc_num,"withdraw",amount,"debited"))

            self.conn.commit()
            print("withdraw successful")

        except ValueError as e:
            print(e)
        except mysql.connector.Error as e:
            self.conn.rollback()
            print(e)

    def transfer(self):
        try:
            sender_acc = int(input("Enter sender acc_no:"))
            receiver_acc = int(input("Enter receiver acc_no:"))
            amount = float(input("Enter amount to transfer(Amount should be greater than zero):"))

            if sender_acc == receiver_acc:
                print("Sender and Receiver Accont Number Can't be Same")
                return

            query = """select * from accounts where acc_no = %s"""
            self.csr.execute(query,(sender_acc,))
            record = self.csr.fetchone()

            if record == None:
                print("Sender not found")
                return

            query = """select balance from accounts where acc_no = %s"""
            self.csr.execute(query,(sender_acc,))    
            row = self.csr.fetchone()

            if row[0]<amount:
                print("Insuuficient Balnace")
                return
            
            query = """update accounts set balance = balance - %s where acc_no = %s"""
            self.csr.execute(query,(amount,sender_acc))

            query = """select * from accounts where acc_no = %s"""
            self.csr.execute(query,(receiver_acc,))
            record = self.csr.fetchone()
            
            if record == None:
                print("Receiver not found")
                self.conn.rollback()
                return
                        
            query = """update accounts set balance = balance + %s where acc_no = %s"""
            self.csr.execute(query,(amount,receiver_acc))

            query = """insert into transactions(acc_no,transaction_type,amount,description)
            values(%s,%s,%s,%s)"""
            self.csr.execute(query,(sender_acc,"Transfer",amount,"Deducted"))

            query = """insert into transactions(acc_no,transaction_type,amount,description)
            values(%s,%s,%s,%s)"""
            self.csr.execute(query,(receiver_acc,"Transfer",amount,"Received"))

            self.conn.commit()
            print("Transfer success")

        except ValueError as e:
            print(e)

        except mysql.connector.Error as e:
            self.conn.rollback()
            print(e)

    def check_balance(self):
        try:
            acc_num = int(input("Enter account number to check balance:"))

            query = "select * from accounts where acc_no = %s"
            self.csr.execute(query,(acc_num,))
            row = self.csr.fetchone()

            if row==None:
                print("Account not found")
                return
            print("Account Number:",row[0])
            print("Username:",row[1])
            print("Balance:",row[4])
            print("Account details fetched successfully")
            self.conn.commit()

        except ValueError as e:
            print(e)
        except mysql.connector.Error as e:
            print(e)

    def search(self):
        try:
            acc_num = int(input("Enter a acc num:"))

            query = """select * from accounts where acc_no = %s"""
            self.csr.execute(query,(acc_num,))
            row = self.csr.fetchone()

            if row == None:
                print("Account not found")
                return

            print(row)
            print("Successfully displayed")
        except Exception as e:
            print(e)

    def view_accounts(self):
        query = """select * from accounts"""
        self.csr.execute(query)
        records = self.csr.fetchall()

        if not records:
            print("accounts not available")
            return 

        for row in records:
           print(*row)
    def update(self):
        try:
            acc_num = int(input("Enter account to update details:"))

            query = """select * from accounts where acc_no = %s"""
            self.csr.execute(query,(acc_num,))
            row = self.csr.fetchone()
            if row == None:
                print("Account not found")
                return

            print("\n 1.To update name")
            print("2.To update phone number")
            print("3.To update address")
            print("4.To update all details")

            choice = int(input("Enter your choice:"))

            match choice:
                case 1:
                    new_name = input("Enter new name:")
                    query = """update accounts set username = %s where acc_no = %s"""
                    self.csr.execute(query,(new_name,acc_num))
                case 2:
                    new_phone = input("Enter a new_phone number:")
                    query = """update accounts set phone = %s where acc_no = %s """
                    self.csr.execute(query,(new_phone,acc_num))
                case 3 :
                    new_address = input("Enter a new address:")
                    query = """update accounts set address = %s where acc_no = %s """
                    self.csr.execute(query,(new_address,acc_num))
                case 4 :
                    new_name = input("Enter a new_name:")
                    new_phone = input("Enter a new_phone number:")
                    new_address = input("Enter a new address:")
                    query = """update accounts set username = %s,phone = %s,address = %s where acc_no = %s """
                    self.csr.execute(query,(new_name,new_phone,new_address,acc_num))
            
                case _:
                    print("Enter a correct value")

            self.conn.commit()
            print("successfully updated") 
        except ValueError as e:
            print(e)
        except mysql.connector.Error as e:
            self.conn.rollback()
            print(e)

    def delete(self):
        try:
            acc_num = int(input("Enter account number to delete:"))

            query = """select * from accounts where acc_no = %s"""
            self.csr.execute(query,(acc_num,))
            row = self.csr.fetchone()

            if row == None:
                print("Account not found")
                return

            if row[4]>0:
                print("Transfer money first")
                return

            confirm = input("You want to delete account:,(yes/no)")
            if confirm.lower() != "yes":
                print("Not deleted account")
                return

            query = """delete from accounts where acc_no = %s"""
            self.csr.execute(query,(acc_num,))
            print(f"Successfully deleted {acc_num} account")

            self.conn.commit()

        except ValueError as e:
            print(e)
        except mysql.connector.Error as e:
            print(e)            

b = bank()
#b.create_account()
#b.deposit()
#b.withdraw()
#b.transfer()
#b.check_balance()
#b.search()
#b.view_accounts()
#b.update()
b.delete()