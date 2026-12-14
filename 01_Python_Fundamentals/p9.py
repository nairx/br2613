# i = 1
# while i<=5:
#     print(i)
#     i=i+1

# i = 1
# while i<=5:
#     print(i,end=" ")
#     i=i+1


# i = 1
# while i<=5:
#     print(i,end=" ")
#     i=i+1
#     if i==3:
#         break
# print("Program Completed")


# i = 0
# while i<=5:
#     i=i+1
#     if i==3:
#         continue
#     print(i,end=" ")
# print("Program Completed")


# i = 1
# while i<=10:
#     i=i+1
#     if i%2==0:
#         print(i)
#     else:
#         continue
# print("Program Completed")

# number = 5
# i = 1
# while i <= 3:
#     num = int(input("Guess the number: "))
#     i = i + 1
#     if num == number:
#         print("Well Done!")
#         break
# print("Better Luck Next Time!")


# number = 5
# i = 1
# while i <= 3:
#     num = int(input("Guess the number: "))
#     i = i + 1
#     if num == number:
#         print("Well Done!")
#         break
# else:
#     print("Better Luck Next Time!")
 

number = 5
while True:
    num = int(input("Guess the number: "))
    if num == number:
        print("Well Done!")
        break