def main():
    import sys
    from functools import reduce

    data = sys.stdin.read().strip().split()

    def process_tests(idx, remaining):
        if remaining == 0:
            return [], idx

        if idx >= len(data):
            return [-1], idx

        x = int(data[idx])
        idx += 1

        if idx + x > len(data):
            return [-1], idx

        nums = list(map(int, data[idx:idx + x]))
        idx += x

        if len(nums) != x:
            result = -1
        else:
            result = reduce(
                lambda a, b: a + b,
                map(lambda y: y ** 4, filter(lambda y: y <= 0, nums)),
                0
            )

        rest, idx = process_tests(idx, remaining - 1)
        return [result] + rest, idx

    t = int(data[0])
    results, _ = process_tests(1, t)

    sys.stdout.write("\n".join(map(str, results)))


if __name__ == "__main__":
    main()
