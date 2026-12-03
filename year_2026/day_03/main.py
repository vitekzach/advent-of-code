import datetime
import time

from year_2026.day_03.functions import ForestAnalyzer

GREEN = "\033[32m"
GREEN_BOLD = "\033[1;32m"
RESET = "\033[0m"

with open("year_2026/day_03/input.txt", "r") as file:
    input_forest = file.read()

f = ForestAnalyzer(forest=input_forest)
t0 = time.perf_counter()
found_squares = f.find_squares(include_rotation=False)
t1 = time.perf_counter()
print(
    f"(Part 1) {GREEN}Found: {GREEN_BOLD}{found_squares}{GREEN} squares and it took {datetime.timedelta(seconds=t1 - t0)}.{RESET}"
)

t0 = time.perf_counter()
found_squares_rotated = f.find_squares(include_rotation=True)
t1 = time.perf_counter()
print(
    f"(Part 2) {GREEN}Found: {GREEN_BOLD}{found_squares_rotated}{GREEN} squares including rotation and it took {datetime.timedelta(seconds=t1 - t0)}.{RESET}"
)