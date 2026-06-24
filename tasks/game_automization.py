previous_number: str = input()
# new_number = ''.join((b, a, d, c))
new_number: str = previous_number[1] + previous_number[0] + previous_number[3] + previous_number[2]
print(new_number)
