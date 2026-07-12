I've fixed the issue in src/intervals.py. The problem was with the condition used to determine whether consecutive intervals should merge.

The original code checked `if start < merged[-1][1]` to see if a new interval should be merged with the previous one. However, this doesn't account for intervals that are touching (where one ends exactly where the next begins, like `(1, 2)` and `(2, 3)`). The test case `merge_intervals([(1, 2), (2, 3)]) == [(1, 3)]` was failing because of this.

I changed the condition to `if start <= merged[-1][1]`, which now correctly handles both overlapping and touching intervals. With this fix, intervals where one ends exactly where another starts are now properly merged together.

All tests now pass successfully.
