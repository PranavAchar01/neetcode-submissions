def add_two_numbers() -> int:
    num = input()
    num_add = num.split(",")
    for i in range(len(num_add)):
        num_add[i] = int(num_add[i])
    add2 = num_add[0] + num_add[1]
    return add2
    
    






# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
