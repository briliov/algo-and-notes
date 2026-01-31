import sys


def get_orders(rocks: list[int],
               orders: list[int]) -> int:
    delivery_count = 0
    rocks.sort(reverse=True) 
    # orders.sort(reverse=True)
    for order in orders:
        for rock in rocks:
            if rock >= order:
                delivery_count += 1
                rocks.remove(rock)
                break
    return delivery_count


if __name__ == "__main__":
    sys.stdin.readline().rstrip()
    stroke_2: str = sys.stdin.readline().rstrip()
    sys.stdin.readline().rstrip()
    stroke_4: str = sys.stdin.readline().rstrip()

    orders: list[int] = [int(weight) for weight in stroke_2.split()]
    rocks: list[int] = [int(weight) for weight in stroke_4.split()]

    delivey_count = get_orders(rocks, orders)
    sys.stdout.write(str(delivey_count))
