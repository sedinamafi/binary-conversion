def decimal_to_binary(decimal_num):
    """
    Converts a non-negative decimal integer to its binary representation.
    """
    if decimal_num == 0:
        return "0"

    binary_digits = []
    while decimal_num > 0:
        remainder = decimal_num % 2
        binary_digits.append(str(remainder))
        decimal_num //= 2  
    binary_digits.reverse()
    return "".join(binary_digits)

decimal_number = int(input("Enter a decimal number: "))

if decimal_number < 0:
    print("Please enter a non-negative decimal number.")
else:
    binary_representation = decimal_to_binary(decimal_number)
    print(f"The binary representation of {decimal_number} is: {binary_representation}")