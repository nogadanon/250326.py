# START
while True :
    _lower = int(input('enter "lower" number: '))
    _higher = int(input('enter "higher" number: '))
    if _lower < _higher :
        break

for i in range(_higher,_lower-1, -1):
    print(i)


# STOP
