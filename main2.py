#Use of pass
for x in range(1,21):
    if x % 20 == 0:
        print(" Twist ")
    elif x % 15 == 0:
        print(" Fizzbuzz ")
    elif x % 5 == 0:
        print(" Buzz ")
    elif x % 3 == 0:
        pass
    else:
        print(x)