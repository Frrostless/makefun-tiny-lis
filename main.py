import bisect
import os

input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(input_dir)[0]
with open(os.path.join(input_dir, name)) as fh:
    nums = iter(map(int, fh.read().split()))

with open(os.path.join(output_dir, name[:-2] + "out"), "w") as out:
    for _ in range(next(nums)):
        tails = []
        for x in (next(nums) for _ in range(next(nums))):
            j = bisect.bisect_left(tails, x)
            tails[j:j + 1] = [x]
        print(len(tails), file=out)
