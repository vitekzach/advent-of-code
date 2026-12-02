from year_2026.day_02.functions import Robot

GREEN = "\033[32m"
GREEN_BOLD = "\033[1;32m"
RESET = "\033[0m"

with open("year_2026/day_02/input.txt", "r") as file:
    program = file.read()

robot = Robot()
for step in program: 
    robot.move_robot(step)

print(f"(Part 1) {GREEN}The robot traveled: {GREEN_BOLD}{robot.distance_traveled}{GREEN} steps.{RESET}")

robot.reset()
robot.maximize_travel(program)

print(f"(Part 2) {GREEN}The robot traveled: {GREEN_BOLD}{robot.distance_traveled}{GREEN} steps.{RESET}")