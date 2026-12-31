weight_coast: int = int(input())
weight: int = int(input())
has: int = int(input())

need: int | float = weight_coast * weight
result: int | float = has - need

print(result)
