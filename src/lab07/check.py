from __future__ import annotations

import random

from src.lab07.search import binary_search, linear_search, two_sum_brute, two_sum_fast
from src.lab07.sorting import bubble_sort, insertion_sort, selection_sort


def check_sorting(fn, trials=100):
    for _ in range(trials):
        n = random.randint(0, 50)
        nums = [random.randint(-100, 100) for _ in range(n)]
        original = list(nums)
        result = fn(nums)
        assert result == sorted(nums), f"{fn.__name__} ошиблась на {nums}: {result}"
        assert nums == original, f"{fn.__name__} изменила исходный список"


def check_search(trials=100):
    assert linear_search([], 1) == -1
    assert binary_search([], 1) == -1
    assert binary_search([5], 5) == 0
    assert binary_search([5], 3) == -1

    for _ in range(trials):
        n = random.randint(0, 50)
        nums = [random.randint(-50, 50) for _ in range(n)]
        sorted_nums = sorted(nums)

        if nums:
            x = random.choice(nums)
            assert linear_search(nums, x) == nums.index(x), f"linear_search: {nums}, x={x}"
            idx = binary_search(sorted_nums, x)
            assert idx != -1 and sorted_nums[idx] == x, f"binary_search: {sorted_nums}, x={x}"

        missing = 999
        assert linear_search(nums, missing) == -1, f"linear_search: {nums}, x={missing}"
        assert binary_search(sorted_nums, missing) == -1, f"binary_search: {sorted_nums}, x={missing}"


def check_two_sum(trials=100):
    assert two_sum_brute([], 0) is None
    assert two_sum_fast([], 0) is None

    for _ in range(trials):
        n = random.randint(0, 50)
        nums = [random.randint(-50, 50) for _ in range(n)]
        target = random.randint(-100, 100)

        res_brute = two_sum_brute(nums, target)
        res_fast = two_sum_fast(nums, target)

        if res_brute is None:
            assert res_fast is None, f"two_sum разошлись на {nums}, target={target}"
        else:
            assert res_fast is not None, f"two_sum разошлись на {nums}, target={target}"
            i, j = res_fast
            assert 0 <= i < j < len(nums) and nums[i] + nums[j] == target, (
                f"two_sum_fast ошиблась на {nums}, target={target}: {res_fast}"
            )


if __name__ == "__main__":
    random.seed(42)
    for fn in (bubble_sort, insertion_sort, selection_sort):
        check_sorting(fn)
    check_search()
    check_two_sum()
    print("OK")
