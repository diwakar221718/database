#flipkart login system
import sys
from database import DBhelper
class flipkart:
    
    def __init__(self):
          #connect to database
          self.db=DBhelper()  #obj of DBhelper class
          self.menu()
          
    def menu(self):
        
        user_input=input("""
                         1.enter 1 to register
                         2.enter 2 to login
                         3.anything else to leave
                         """)      
        
        if user_input=="1":
            self.register()
            
        elif user_input=="2":
            self.login()
            
        else:
            sys.exit(1000)     
            
    def menu_login(self):
        input("""
              1.enter 1 to see profile
              2.enter 2 to edit profile 
              3.enter 3 to delete profile
              4.enter 4 to logout""")           
            
    def register(self):
        id=int(input("enter the id:"))
        name=input("enter the name:")  
        email=input("enter the email:")
        password=input("enter the password:")
        
        response=self.db.register(id,name,email,password)
        if response:
            print("registration successfull")
        else:
            print("registration faild")    
        self.menu()     
    
    
    def login(self):
        email=input("enter email:")
        password=input("enter password:")
        
        data=self.db.search(email,password)
        
        if len(data)==0:
            print("incorrect email/password")
            self.login()    
        else:
            print('hello',data[0][1])    #data[0]=tuple which is inside list
            self.menu_login()
        
a=flipkart()    