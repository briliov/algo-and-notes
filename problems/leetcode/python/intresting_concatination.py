first_number, second_number = int(input()), int(input())

ones: int = (first_number % 10 + second_number % 10) % 10
tens: int = ((first_number % 100) // 10 + (second_number % 100) // 10) % 10
hungreds: int = (first_number // 100 + second_number // 100) % 10

print(hungreds * 100 + tens * 10 + ones)
