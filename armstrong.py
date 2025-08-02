def find_armstrong_number(start, end):
    armstrong_numbers = []
    for num in range(start, end + 1):
        num_str = str(num)
        n = len(str(num))
        sum_of_powers = sum(int(digit) ** n for digit in num_str)
        if sum_of_powers == num:
            armstrong_numbers.append(num)
    return armstrong_numbers


# Example Usage
start = int(input('Enter start of range: '))
end = int(input("Enter end of range: "))
result  = find_armstrong_number(start, end)
print(f"Armstrong numbers between {start} and {end}: {result}")
