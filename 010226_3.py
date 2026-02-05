# START
import random
#1
print(random.randint(1, 6))

#2
print(random.randint(20, 200))

#3
print(random.sample(range(10, 20), 8))

#4
print(random.sample(range(12, 48 + 3, 3),random.randint(1,4)))

#5
print(random.choice(["red" , 'green' , 'blue', 'orange', 'white']))

#6
x = int(input("Enter a number x: "))
y = int(input("Enter a number y: "))
z = int(input("Enter a number z: "))
print(random.choice([x,y,z]))

#7
print(random.uniform(35, 37.5))


# STOP
