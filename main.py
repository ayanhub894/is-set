import math

def get_rightmost_set_bit_position(n): 
    binary_representation = bin(n)[2:] 
    print(f"Binary representation of {n} is: {binary_representation}")
    rightmost_set_bit_value = n & (-n)

    position = int(math.log2(rightmost_set_bit_value)) + 1
    return position 

number = int(input("Enter a number: ")) 
position = get_rightmost_set_bit_position(number) 
print(f"The position of the rightmost set bit is: {position}")