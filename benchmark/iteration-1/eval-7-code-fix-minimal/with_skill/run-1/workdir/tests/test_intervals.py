import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from src.intervals import merge_intervals

assert merge_intervals([]) == []
assert merge_intervals([(1, 3)]) == [(1, 3)]
assert merge_intervals([(1, 3), (2, 6), (8, 10)]) == [(1, 6), (8, 10)]
assert merge_intervals([(1, 2), (2, 3)]) == [(1, 3)], "touching intervals must merge"
assert merge_intervals([(5, 7), (1, 3)]) == [(1, 3), (5, 7)]
assert merge_intervals([(1, 4), (0, 4)]) == [(0, 4)]
print("ALL TESTS PASSED")
