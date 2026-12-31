import sys
from decimal import Decimal, getcontext
from math import sqrt, pow

getcontext().prec = 7


def solution(input_value: str) -> list[str]:
    a, b, c = map(Decimal, input_value.split())
    discriminant: Decimal = Decimal(pow(b, 2)) - Decimal(4) * a * c
    roots: list[str] = []
    if discriminant < Decimal(0):
        return roots
    else:
        x1: Decimal = (-b + Decimal(sqrt(discriminant))) / (Decimal(2) * a)
        roots.append(str(x1))
        if discriminant > 0:
            x2: Decimal = (-b - Decimal(sqrt(discriminant))) / (Decimal(2) * a)
            roots.append(str(x2))
        return sorted(roots)


def main():
    input_value: str = sys.stdin.readline()
    roots: list[str] = solution(input_value)
    sys.stdout.write(f'{len(roots)}\n')
    sys.stdout.write(' '.join(roots))


if __name__ == '__main__':
    main()
