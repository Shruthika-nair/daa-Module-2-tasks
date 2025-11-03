# Convert and integer to binary equivalent, take a random position, check if the position is 0 or 1 and print true or false accordinly

import random

num = int(input("Enter an integer: "))


binary = bin(num)[2:]
print("Binary equivalent:", binary)


pos = random.randint(0, len(binary) - 1)
print("Random position chosen:", pos)


bit = binary[-(pos + 1)]  


if bit == '1':
    print(True)
else:
    print(False)
