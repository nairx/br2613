# try:
#     a = "10"
#     b = 0
#     result = a / b 
#     print(result)
# except ZeroDivisionError:
#     print("Cannot divide by zero")


# try:
#     a = 10
#     b = 0
#     result = a / b 
# except ZeroDivisionError:
#     print("Cannot divide by zero")
# else:
#     print(result)
# finally:
#     print("Program completed")

# try:
#     a = "10"
#     b = 0
#     result = a / b 
#     print(result)
# except ZeroDivisionError:
#     print("Cannot divide by zero")
# except TypeError:
#     print("Only numeric values are allowed")

# try:
#     a = "10"
#     b = 0
#     result = a / b 
#     print(result)
# except:
#     print("Something went wrong")


# class InSufficientBalanceError(Exception):
#     pass

# balance = 5000
# withdraw = int(input("Enter withdrawal amount"))
# try:
#     if withdraw > balance:
#         raise InSufficientBalanceError("Insufficient Funds")
# except InSufficientBalanceError as e:
#     print(e)



# class InSufficientBalanceError(Exception):
#     pass

# balance = 5000
# withdraw = int(input("Enter withdrawal amount"))
# try:
#     if withdraw > balance:
#         raise ValueError("Insufficient Funds")
# except ValueError as e:
#     print(e)