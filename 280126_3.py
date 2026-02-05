# START

x = int(input('enter a number '))
if x <= 1 :
    print('not a prime number')
else:
    i = 2
    while True:
        if x % i == 0 or x == i :
            break
        i += 1
if x == i :
    print('prime number')
else:
    print('not a prime number')






# STOP
