from year_2026.day_01.functions import Inventory

GREEN = "\033[32m"
GREEN_BOLD = "\033[1;32m"
RESET = "\033[0m"

with open("year_2026/day_01/input.txt", 'r') as file:
    ids_raw = file.readlines()

ids_int = [int(x) for x in ids_raw]

inv = Inventory(ids_int)
most_common_mult = inv.get_top_n_multiplied(3)

print(f"(Part 1) {GREEN}The final answer is: {GREEN_BOLD}{most_common_mult}{RESET}")

least_common_mult = inv.get_bottom_n_multiplied(3)
print(f"(Part 2) {GREEN}The final answer is: {GREEN_BOLD}{least_common_mult}{RESET}")