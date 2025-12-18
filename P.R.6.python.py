while True:
    print("-*"*30)
    print("Welcome to Personal Journal Manager ")
    print("Please select an option:")
    print("-*"*30)
    print('1. Add a New Entry')
    print('2. View All Entries')
    print('3. Search for an Entry')
    print('4. Delete All Entry')
    print('5. Exit')
    print("-*"*30)
    choice=int(input("Enter Your Choice:-"))
    match choice:
        case 1:
            from datetime import datetime
            now=datetime.now()
            str_time=now.strftime("%d-%m-%y %H:%M:%S")           
            c=open("journal1.txt","a")
            c.write("\n")
            c.write("\n")
            c.write(str_time)
            c.write("\n")
            c.write(input("Enter your journal entry:"))
            c.write=("\n")
            print("Your entry added successfully!")
            c.close()
            print("-*"*30)
        case 2:
            c=open("journal1.txt","r")   
            print("Your Journal Entries")
            print("--"*30)
            if c==None:
              print("Empty file or file not exist")
            else:
              for i  in c.readlines():
                  print(i,end=" ")
            print("\n","--"*30)
            c.close()     
        case 3:
            c=open("journal1.txt","r")
            search=input("Enter a keyword or date to search: ")
            found=False
            lines=c.readlines()
            if search.isalpha():
             for i, lines in enumerate(c):
                 if search.lower() in lines.lower():
                    if i > 0:
                        print(lines[i-1].strip())
                        found=True
                    print(lines.strip())
            elif search.isdigit():
             for i, lines in enumerate(c):
                 print(lines.strip())  
                 print(lines[i+1].strip)
             found=True    
            if not found:
                print("Not found")   
            c.close()  
        case 4:
            option=input("Are you sure you want to delete all entries? (yes/no): ")
            text=option.lower()
            if text=="yes":
                c=open("journal1.txt","w")
                if c==None:
                    print("No entries to delete")
                else:
                    c.write("")
                    c.close()
                print("deleted successfully")
            else:
                print("Thank you for not deleting file")      
        case 5:
            print("You exited successfully!")
            break
        case _:
            print("please select correct option!")
            continue