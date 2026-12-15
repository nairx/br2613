# i=1
# while i <= 5:
#     print(i)
#     i=i+1

# for i in range(5):
#     print(i)

# for i in range(1,6):
#     print(i)

# for i in range(1,10,2):
#     print(i)

number = 5
for i in range(3):
    num = int(input("Guess the number: "))
    if num == number:
        print("Well Done!")
        break
else:
    print("Better Luck Next Time!")