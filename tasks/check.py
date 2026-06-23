name: str = input()
weight_coast: int = int(input())
weight: int = int(input())
has: int = int(input())

coast: int = weight_coast * weight
result: int = has - coast

print(
    f"""Чек
{name} - {weight}кг - {weight_coast}руб/кг
Итого: {coast}руб
Внесено: {has}руб
Сдача: {result}руб
    """
)
