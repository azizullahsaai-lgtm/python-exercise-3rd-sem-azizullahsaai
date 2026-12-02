
# with open("students.txt", "w") as file:
#     file.write("Aziz\n")
#     file.write("Ali\n")

# try:
#     number = int(input("Enter number: "))
#     print(100 / number)

# except ValueError:
#     print("Please enter a number.")

# except ZeroDivisionError:
#     print("You cannot divide by zero.")




# try:
#     number = int(input("Enter your number"))
#     print(100 / number)

# except ValueError:
#     print("Please enter a number")

# except ZeroDivisionError:
#     print("You can't divide by zero.")





# try:
#     number = int(input("Number:"))

# except ValueError:
#     print("Invalid integer: ")
# else:
#     print("Valid number:", number)


# class InvalidOperationError(Exception):
#     pass


# def calculate(a, b, operator):

#     if operator == "+":
#         return a + b

#     if operator == "-":
#         return a - b

#     if operator == "*":
#         return a * b

#     if operator == "/":
#         return a / b

#     raise InvalidOperationError(
#         f"Unsupported operator: {operator}"
#     )


# while True:

#     try:
#         a = float(input("First number: "))
#         b = float(input("Second number: "))
#         operator = input("Operator (+ - * /): ")

#         result = calculate(a, b, operator)

#     except ValueError:
#         print("Please enter valid numbers.")

#     except ZeroDivisionError:
#         print("Cannot divide by zero.")

#     except InvalidOperationError as error:
#         print(error)

#     else:
#         print("Result:", result)
#         break

#     finally:
#         print("Calculation attempt finished.\n")

# import tkinter as tk

# root = tk.Tk()

# root.title("My First GUI")
# root.geometry("500x300")

# root.mainloop()





# import tkinter as tk

# root = tk.Tk()
# root.title("VS Code Tkinter Test")
# root.geometry("300x100")

# label = tk.Label(root, text="Tkinter is working perfectly!")
# label.pack(pady=20)

# root.mainloop()



# name = input("This is your name: ")


# print("I love you!      ", name)


# country = input("Where are you from: ")
# print("I'am from", country )

# age = int(input("How old are you:"))
# print("Today: You are ", age + 3, " years old")



# num1 = input("Enter your first number:")
# num2 = input("Enter your second number:")
# print("This is the sum Of your numbers ", num1+num2 )


# def say_janam():
#     print("Hello my babay")
 

# say_janam()

# def welcome(name):

#  print("welcome", name)
 
# welcome("Ali")
# welcome("jawad")
# welcome("Zainab")




# def number(a, b):

#     return(a+b)




# result = number(44,22)

# print(result)



# for i in range (1,3):
#     print(i*2)
   

# i = 1
# while i >= 6:

#  print(i)

# i = i + 1





# for i in range (1, 10):
#     if i == 6:
#         continue
#     print(i)



# for i in range(4):
#     for p in range(4):
#         print(i, p)


import tkinter as tk

root = tk.Tk()

root.title("I'm Aziz")
root.geometry("300x400")
label = tk.Label(root, text="I'm not aziz: ")


root.mainloop()






