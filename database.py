#flipkart login system
import mysql.connector as sql
import sys
class DBhelper:
    def __init__(self):
        try:
            #connecting to database
            self.conn=sql.connect(
                host="localhost",
                user="root",
                password="Dy@221718",     
                database="flipkart"
            )
            
            self.mycursor=self.conn.cursor()     #use to talk with database
        except:
            print("some error occur. could not connected to databse")    
            sys.exit(0)
        else:
            print("connected to database")
            
    
    def register(self,id,name,email,password):
        try:
            self.mycursor.execute("""
                                INSERT INTO `users` (`id`,`name`,`email`,`password`) VALUES ('{}','{}','{}','{}');
                                """.format(id,name,email,password))        
            
            self.conn.commit()

        except:
            return -1
        else:
            return 1
        
    def search(self,email,password):
        self.mycursor.execute("""
                             SELECT * FROM `users` WHERE email="{}" AND password="{}";
                              """.format(email,password))  
        
        data=self.mycursor.fetchall()  
        
        return data