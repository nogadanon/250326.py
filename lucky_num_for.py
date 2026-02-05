# START
import random
lucky = random.randint(1,100+1)
print(lucky)
for _ in range(7):
    y = int(input('enter number between 1 and 100: '))
    while y < 1 or y > 100 :
        print('Invalid number. try again')
        y = int(input('enter number between 1 and 100: '))
    if y == lucky:
        print('Bingo')
        break
    if y < lucky and _ != 6:
        print('guess higer')
    if y > lucky and _ != 6:
        print('guess lower')
print('the lucky number is- ', lucky)
if y != lucky:
    print('player loose')




# STOP
'''
import random
i = 0
lucky = random.randint(1,100+1)
for _ in range(7):
    print(lucky)
    y = int(input('enter number between 1 and 100: '))
    while y < 1 or y > 100 :
        print('Invalid number. try again')
        y = int(input('enter number between 1 and 100: '))
    if y == lucky:
        print('Bingo')
        break
    if y < lucky:
        print('guess higer')
    if y > lucky:
        print('guess lower')
print('the lucky number is- ', lucky)
if y != lucky:
    print('player loose')
'''