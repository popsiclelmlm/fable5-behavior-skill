import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from src.duration import parse_duration

assert parse_duration("90s") == 90
assert parse_duration("2h") == 7200
assert parse_duration("45m") == 2700
assert parse_duration("1h30m") == 5400
assert parse_duration("1h2m3s") == 3723
try:
    parse_duration("abc")
    raise SystemExit("expected ValueError for invalid input")
except ValueError:
    pass
print("ALL TESTS PASSED")
