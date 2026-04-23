import sys

def main():
    # read input
    read_input = sys.stdin.read()
    lines = read_input.split('\n')
    lines = list(filter(lambda x: x.strip() != '', lines))

    #read test case
    testcase = int(lines[0])

    results = []

    def solve(index, case_number):
        # read x
        if case_number == 0:
            return

        x = int(lines[index])
        numbers = lines[index+1].split()


        if len(numbers) != x:
            results.append('-1')
            solve(index + 2, case_number - 1)
            return

        def power_of_four(i, total):
            if i == len(numbers):
                return total
            val = int(numbers[i])

            if val <= 0:
                total = total + (val * val * val * val)

            return power_of_four(i + 1, total)

        result = power_of_four(0, 0)
        results.append(str(result))
        solve(index + 2, case_number - 1)

    solve(1, testcase)

    print('\n'.join(results))



if __name__ == "__main__":
    main()


