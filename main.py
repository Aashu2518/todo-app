while True:
    print("1.Add Task 2.View 3.Exit")
    c=input()

    if c=="1":
        t=input("Task:")
        open("todo.txt","a").write(t+"\n")
    elif c=="2":
        print(open("todo.txt").read())
    else:
        break
