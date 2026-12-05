print("Exception handling")
print("Adding two exception at a same time")
try:
    num=int(input("Enter a number:"))
    result=100/num
    print("Result:",result)


except ValueError:
    print("Please enter a valid input")
    
except ZeroDivisionError:
    print("Number cannot divide by zero")

else:
    print("program executed successfully")
    
finally:   
    print("This is mandatory block")