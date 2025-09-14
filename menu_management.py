def menu(l):
    while(True):
        b=input("enter any option:\nadd\tremove\tsearch\texit :")
        match b:
            case "add":
                a=input("add item=")
                l.append(a)
                print("Updated menu=",l)
            case "remove":
                a=input("remove item=")
                if a in l:
                    l.remove(a)
                    print("Updated menu=",l)
                else:
                    print("item doesn't exist")
            case "search":
                a=input("check item=")
                if a in l:
                    print(f"Availability:{a} is available")
                else:
                    print(f"Availability:{a} is not available")
            case "exit":
                print("exited.....")
                break
            case _:
                print("invalid option")
item=input("enter , seperated list of items:").split(",")
menu(item)


            

    