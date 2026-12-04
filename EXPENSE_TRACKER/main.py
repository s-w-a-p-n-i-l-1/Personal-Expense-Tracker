import mysql.connector

print("----------------------------")
print("Personal Expense Tracker")
print("----------------------------")


#                                    =============================================== conn.sql

def connect_db():
    try:
        conn=mysql.connector.connect(
            host="localhost",
            user="root",
            password="Enter your Password",
            database="expense_tracker"
            )
        return conn
    except mysql.connector.Error as e:
          print(" Database Connection Fail",e)
          return None
                  
                                                                                       # ADD expense function*******************
def add_expense():
    try:
        amount=float(input("enter the amount -> "))
        if amount<=0:
            print("***** Enter Positive amount ******")
            #we are using return because in funcion we need to return value 
            return
    except ValueError:
            print("****** Enter the number only *********")
            return
    
    category=input("entre the category -> ").strip()
    description=(input("enter the reason -> ")).strip()


    # call traveller
    conn=connect_db() #===========================================database connection function 
    if conn is None:
        return
    cursor=None
    try:
        cursor=conn.cursor()

        # get query for traveller 
        query="""
          INSERT INTO expense(amount,category,description) 
          VALUES (%s,%s,%s)"""

      # get values for traveller
        values=(amount,category,description)

      #execute them both using traveller 
        cursor.execute(query,values)

      #save the process 
        conn.commit()
        print("Expense added successfully!")
    except mysql.connector.Error as e:
        print("something error",e)

    finally:
        if cursor is not None:
            cursor.close()
        if conn.is_connected():
            conn.close()
    #-------------------------------------------------------------------------------------------

                                                                                       # VIEW expense function****************
def view_expense():

    conn=connect_db()
    if conn is None:
         return
    cursor=None
    try:
        cursor=conn.cursor()
        query="SELECT * FROM expense"

        cursor.execute(query)
        expenses=cursor.fetchall()

        if len(expenses)==0:
            print("NO Data Found")
        else : 
             for expense in expenses:
                print(f"--------------- your expense is ---------------{expense[0]}")
             # print(f'id      ->   {expense[0]}')
                print(f'amount  ->   {expense[1]}')
                print(f'categroy->   {expense[2]}')
                print(f'reason  ->   {expense[3]}')
                print(f'time and->   {expense[4]}')
    except mysql.connector.Error as e:
        print(" error coour : ",e)

    finally:
        if cursor is not None:
            cursor.close()
        if conn.is_connected():
            conn.close()
                                                                                      # DELETE expense function****************
def del_expense(): 

    view_expense()

    
    try:
        expense_id=int(input("enter the id you want to delete"))
            
    except ValueError:
        print(" enter the correct number you want to delete !!!! ")
        return
    
    conn=connect_db()
    if conn is None:
        return
    cursor=None
    try:
        confirm = input("Are you sure you want to delete? (yes/no): ").lower()
        if confirm.lower() in ("y","yes"):
            cursor=conn.cursor()
            query="DELETE from expense WHERE id=%s"
            cursor.execute(query,(expense_id,))
            conn.commit()
            if cursor.rowcount>0:
                print("******************* Deleted Successfully ******************")
            else:
                print("!!!!!!!!!!!!!!!!  NOPE  !!!!!!!!!!!!!!!!!!!!!!!!")
        else:
            print("=====================Deleting Cancled========================")
    except mysql.connector.Error as e:
        print(" your error is : ",e)
    finally:
        if cursor is not None:
            cursor.close()
        if conn.is_connected():
            conn.close()

def upd_expense():
    view_expense()
    try:
        new_id=int(input(" enter the expense ID. -> "))
        if new_id<=0:
            print(" id must be positive ")
            return
        new_amount=float(input("enter the new amount -> "))
        if new_id<=0:
            print(" Value must be positive ")
            return
        new_category=input("enter thhe new category -> ").strip()
        if not new_category:
            print(" Category cannot be empty ")
        new_desc=input("enter the new description.").strip()
    except ValueError:
        print(" Enter Valid Input ")
        return

    conn=connect_db()
    if conn is None:
        return
    cursor=None
    try:
        cursor=conn.cursor()
        query="UPDATE expense SET amount=%s,category=%s,description=%s WHERE id =%s"
        value=(new_amount,new_category,new_desc,new_id)
        cursor.execute(query,(value))
        conn.commit()
        if cursor.rowcount>0:
            print(" Executed successfully ")
        else:
            print("             NOPE                 ")
    except mysql.connector.Error as e:
        print(" your error is : ",e)

    finally:
        if cursor is not None:
            cursor.close()
        if conn.is_connected():
            conn.close()

    
                                                                                  # SEARCH expense function****************
def search_expense():
    search_cat=input("Enter the Category you want to Find -> ")
        
    conn=connect_db()
    if conn is None:
        return
    cursor=None
    try:
        cursor=conn.cursor()
        query="SELECT * FROM expense WHERE category LIKE %s"
        values = (f"%{search_cat}%",)

        cursor.execute(query,values)
        expenses=cursor.fetchall()
        if len(expenses)==0:
            print("+++++++++++ No Data FOUND ++++++++++++++++")
        else:
            print("------------This is your data ---------------")

            for expense in expenses:
                print(f'id is ------------>   {expense[0]}  <------------')
                print(f'amount  ->   {expense[1]}')
                print(f'categroy->   {expense[2]}')
                print(f'reason  ->   {expense[3]}')
                print(f'time and->   {expense[4]}')
    except mysql.connector.Error as e:
        print(" yout error is : ",e) 
    finally:
        if cursor is not None:
            cursor.close()
        if conn.is_connected():
            conn.close()
        
                                                                               # CALCULATE expense function****************
def cal_expense():
    conn=connect_db()
    if conn is None:
        return
    cursor=None
    try:
        cursor=conn.cursor()
        query="SELECT SUM(amount) FROM expense"
        cursor.execute(query)
        val=cursor.fetchone()
        print(f"total is -----------> {val[0]}")
    except mysql.connector.Error as e:
        print(" your error is ",e)
    finally:
        if cursor is not None:
            cursor.close()
        if conn.is_connected():
            conn.close()

#-----------------------------------------------------------------------------------------------------------------------------

while True:
    print("1.Enter the amount")
    print("2.view Expense")
    print("3.Delete Expense")
    print("4.Update Expense")
    print("5.Search")
    print("6.Calculate Total")
    print("0.exit")

    try:
        i=int(input("enter the option -> "))
    except ValueError:
        print("enter valid choice ")
        continue
    if i==1:
        add_expense()
    elif i==2:
        view_expense()
    elif i==3: 
        del_expense()
    elif i==4:
        upd_expense()
    elif i==5: 
        search_expense()
    elif i==6: 
        cal_expense()
    elif i==0: 
        print("Thankyou For visiting")
        break
    else:
          print("enter the valid input")
