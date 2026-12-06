import datetime
import time

from year_2026.day_06.functions import LightGrid

GREEN = "\033[32m"
GREEN_BOLD = "\033[1;32m"
RESET = "\033[0m"

with open("year_2026/day_06/input.txt", "r") as file:
    gird = file.read()


l = LightGrid(inputs=gird)
l.analyze_grid()
t0 = time.perf_counter()
node = l.find_center()
t1 = time.perf_counter()
d = datetime.timedelta(seconds=t1 - t0)
print(
    f"(Part 1) {GREEN} Center node is {GREEN_BOLD}{node}{GREEN}. It took {d} to compute.{RESET}"
)
t0 = time.perf_counter()
l.build_matrix()
new_coords = l.find_coordinates(
    [("1", "30", "47"), ("2", "59", "29"), ("3", "35", "56")], "2026"
)
t1 = time.perf_counter()
d = datetime.timedelta(seconds=t1 - t0)
print(
    f"(Part 2) {GREEN} New coordinates are {GREEN_BOLD}{new_coords}{GREEN}. Input them the other way! It took {d} to compute.{RESET}"
)
