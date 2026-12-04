import datetime
import time

from year_2026.day_04.functions import BarcodeAnalyzer

GREEN = "\033[32m"
GREEN_BOLD = "\033[1;32m"
RESET = "\033[0m"

with open("year_2026/day_04/input.txt", "r") as file:
    codes_raw = file.read()
    codes_split = codes_raw.splitlines()
    code_singular = codes_raw.replace("\n", "")



b = BarcodeAnalyzer()
t0 = time.perf_counter()
for code in codes_split:
    b.analyze_barcode(code)
t1 = time.perf_counter()
d = datetime.timedelta(seconds=t1 - t0)
print(
    f"(Part 1) {GREEN_BOLD}{b.instructions}{GREEN} instructions needed. It took {d} to compute.{RESET}"
)

t0 = time.perf_counter()
b.reset()
b.analyze_barcode(code_singular)
t1 = time.perf_counter()
d = datetime.timedelta(seconds=t1 - t0)
print(
    f"(Part 2) {GREEN_BOLD}{b.instructions}{GREEN} instructions needed. It took {d} to compute.{RESET}"
)
# b.analyze_barcode("123456789")
# b.analyze_barcode("???")
# b.analyze_barcode("1?1")
# b.analyze_barcode("1?1r")

# with open("year_2026/day_03/input.txt", "r") as file:
#     input_forest = file.read()

# f = ForestAnalyzer(forest=input_forest)
# t0 = time.perf_counter()
# found_squares = f.find_squares(include_rotation=False)
# t1 = time.perf_counter()
# print(
#     f"(Part 1) {GREEN}Found: {GREEN_BOLD}{found_squares}{GREEN} squares and it took {datetime.timedelta(seconds=t1 - t0)}.{RESET}"
# )

# t0 = time.perf_counter()
# found_squares_rotated = f.find_squares(include_rotation=True)
# t1 = time.perf_counter()
# print(
#     f"(Part 2) {GREEN}Found: {GREEN_BOLD}{found_squares_rotated}{GREEN} squares including rotation and it took {datetime.timedelta(seconds=t1 - t0)}.{RESET}"
# )
