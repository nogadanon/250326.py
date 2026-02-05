# START
_neg = 0
_pos = 0
_max = None
_sum = 0
while True:
    x = int(input('enter a number'))
    if x == 0 :
        continue
    if x < 0:
        _neg += 1
        continue
    _pos += 1
    _sum += x
    if _max is None or x > _max:
        _max = x
    if x % 7 == 0:
        break

if _max is not None:
    print('the highest positive number is: ', _max)
print('Sum of positive numbers: ', _sum)
print('The number of negative numbers recorded: ', _neg)
print('The number of positive numbers received: ', _pos)



# STOP
