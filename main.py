# START

x:int = int(input("Enter rating in range 1-5"))
is_valid: bool = x >= 1 | x <= 5
if is_valid:
    print('in range')
else:
    print('out of range')

is_best: bool = x == 5
if is_best:
    print('highest scor')
else:
    print('not highest scor')

is_medium: bool = x >= 2 | x <= 4
if not is_medium:
    print('scor high or low')
else:
    print('medium scor')

print()

# תרגיל 2

y:int = int(input("Enter a number"))
is_positive: bool = y > 0
if is_positive:
    print('positive number')
elif y == 0:
    print('zero')
else:
    print('negative number')

print()

# תרגיל 3

z: int = int(input("Enter a number"))
is_even: bool = z % 2 == 0
if is_even:
    print('even number')
else:
    print('odd number')










# STOP
