"""Tiny LIS: for each test case, print the length of the longest strictly
increasing subsequence (patience sorting with bisect_left)."""
import bisect
import os


def lis_length(values):
    tails = []
    for x in values:
        k = bisect.bisect_left(tails, x)
        if k == len(tails):
            tails.append(x)
        else:
            tails[k] = x
    return len(tails)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    (name,) = os.listdir(input_dir)
    with open(os.path.join(input_dir, name)) as f:
        numbers = map(int, f.read().split())
    answers = []
    for _ in range(next(numbers)):
        n = next(numbers)
        case = [next(numbers) for _ in range(n)]
        answers.append(str(lis_length(case)))
    out_name = name[:-2] + "out"
    with open(os.path.join(output_dir, out_name), "w") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
