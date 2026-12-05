import datetime
import time

from year_2026.day_05.functions import Microwave

GREEN = "\033[32m"
GREEN_BOLD = "\033[1;32m"
RESET = "\033[0m"

with open("year_2026/day_05/input.txt", "r") as file:
    buttons = file.read()


m = Microwave(buttons=buttons)
t0 = time.perf_counter()
_, summ = m.get_obtainable_values(max_iteration=3)
t1 = time.perf_counter()
d = datetime.timedelta(seconds=t1 - t0)
print(
    f"(Part 1) {GREEN} Sum of all reachable states is {GREEN_BOLD}{summ}{GREEN}. It took {d} to compute.{RESET}"
)


t0 = time.perf_counter()
_, summ = m.get_obtainable_values_infinite(max_digits=4)
t1 = time.perf_counter()
d = datetime.timedelta(seconds=t1 - t0)
print(
    f"(Part 2) {GREEN} Sum of all reachable states is {GREEN_BOLD}{summ}{GREEN}. It took {d} to compute.{RESET}"
)
