import sys


def block_merge_sort(arr: list[int]):
    n = len(arr)
    count = 0
    r = 0

    for i in range(n):
        if arr[i] > r:
            r = arr[i]
        if r == i:
            count += 1
            r = -1
    
    return count


if __name__ == '__main__':
    sys.stdin.readline()
    stroke_2: str = sys.stdin.readline().rstrip()

    arr = [int(number) for number in stroke_2.split()]

    result = block_merge_sort(arr)

    sys.stdout.write(str(result))
