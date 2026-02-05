# START
import random
i = 0
lucky = random.randint(1,100+1)
while i < 7 :
    print(lucky)
    y = int(input('enter number between 1 and 100: '))
    if y < 1 or y > 100 :
        print('Invalid number. try again')
        continue
    if y == lucky:
        print('Bingo')
        break
    if y < lucky:
        print('guess higer')
    if y > lucky:
        print('guess lower')
    i += 1
print('the lucky number is- ', lucky)
if i == 7 :
    print('player loose')




# STOP
