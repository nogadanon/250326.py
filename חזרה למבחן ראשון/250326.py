#2

def star_odd(_string: str) -> bool:
    return all(i == "*" for i in _string[1::2])

if star_odd("1*2*3*4*"):
    print('Yes')
else:
    print('No')


#3
import random

def amount_num(limit: int = 42) -> int:
    num_list = []
    while sum(num_list) < limit:
        x = random.randint(1, 10)
        num_list.append(x)
    print(num_list)
    print(sum(num_list))
    return len(num_list)

print(amount_num())

#4

def percentage_tank() -> str:
    while True:
        try:
            x = int(input("How many liters to fill? "))
            y = int(input("What is the total volume of the fuel tank? "))
            percent = (x / y) * 100
            if percent > 100 or percent < 0:
                print('You entered a negative number / more than it can hold. Try again.')
                continue
        except ValueError:
            print("you should enter only a whole non-negative number. try again")
            continue
        match percent:
            case _ if 95 <= percent <= 100:
                print(f'{percent}% -> fool')
            case _ if 0 <= percent <= 5:
                print(f'{percent}% -> empty')
            case _ :
                print(f'{percent:.2f}%')


#print(percentage_tank())

#5

def snake_case(_string: str) -> str:
    list1 = list(_string)
    for i in range(len(list1)):
        if list1[i].isupper():
            list1[i] = list1[i].lower()
            list1.insert(i, "_")
    return "".join(list1)

print(snake_case("preferredFirstName"))

#6

def word_frequencies(text: str) -> dict:
    word_list = text.lower().split()
    dict1 = {}
    for word in word_list:
        dict1[word] = word_list.count(word)
    return dict1
print(word_frequencies("To be or not to be"))

#7

def check_sender(email: str) -> bool:
    try:
        list1 = email.split("@")
        name_list = []
        name_list.append(list1[0].split(".")[0])
        name_list.append(list1[0].split(".")[1])
        org_end_list = []
        org_end_list.append(list1[1].split(".")[0])
        org_end_list.append(list1[1].split(".")[1])
        org_end_list.append(list1[1].split(".")[2])
    except Exception as e:
        return False
    for i in name_list:
        if len(i) < 2:
            return False
    if len(org_end_list[0]) < 3:
        return False
    for i in org_end_list[1::]:
        if len(i) < 2:
            return False
    return True

print(check_sender("stephen.marquard@uct.ac.za"))




