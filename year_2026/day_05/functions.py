GREEN = "\033[32m"
GREEN_BOLD = "\033[1;32m"
RED = "\033[31m"
RESET = "\033[0m"


from collections import deque
from dataclasses import dataclass, field
from enum import Enum


class Action(Enum):
    Insert = "↓"
    Multiply = "*"
    Divide = "/"
    Replace = "→"
    Octogonal = "[oct]"
    Delete = "←"


@dataclass(frozen=True, slots=True, kw_only=True)
class Button:
    action: Action
    pre_value: str | None = None
    post_value: str | None = None

    def __repr__(self) -> str:
        return f"[{self.pre_value if self.pre_value is not None else ''}{self.action.value}{self.post_value if self.post_value is not None else ''}]"


@dataclass(frozen=True, slots=True, kw_only=True)
class ReachableState:
    display_value: str
    buttons_pressed: tuple[Button, ...] = field(default_factory=tuple)


class Microwave:
    def __init__(self, buttons: str) -> None:
        self.buttons = self.parse_buttons(buttons)
        # print(self.buttons)
        self.reset()

    def reset(self) -> None:
        self.display: str = "0"
        self.reachable_values: list[ReachableState] = []

    @staticmethod
    def parse_buttons(buttons: str) -> list[Button]:
        parsed_buttons = []
        for button in buttons.split(" "):
            # print(f"Parsing button {button}")
            button = button[1:-1]
            # print(button)
            match button:
                case x if "*" in x:
                    b = Button(action=Action.Multiply, post_value=button[1:])
                    # print(f"\t{GREEN} button {b}{RESET}")
                    parsed_buttons.append(b)
                case x if "/" in x:
                    b = Button(action=Action.Divide, post_value=button[1:])
                    # print(f"\t{GREEN} button {b}{RESET}")
                    parsed_buttons.append(b)
                case x if "->" in x:
                    values = button.split("->")
                    b = Button(
                        action=Action.Replace, pre_value=values[0], post_value=values[1]
                    )
                    # print(f"\t{GREEN} button {b}{RESET}")
                    parsed_buttons.append(b)
                case "oct":
                    b = Button(action=Action.Octogonal)
                    # print(f"\t{GREEN} button {b}{RESET}")
                    parsed_buttons.append(b)
                case "bksp":
                    b = Button(action=Action.Delete)
                    # print(f"\t{GREEN} button {b}{RESET}")
                    parsed_buttons.append(b)
                case _:
                    b = Button(action=Action.Insert, post_value=button)
                    # print(f"\t{GREEN} button {b}{RESET}")
                    parsed_buttons.append(b)

        return parsed_buttons

    def press_button(self, button: Button) -> None:
        match button.action:
            case Action.Insert:
                if not isinstance(button.post_value, str):
                    raise TypeError("Post value for insert button mut be defined")
                if self.display == "0":
                    self.display = button.post_value
                else:
                    self.display += button.post_value
            case Action.Multiply:
                if not isinstance(button.post_value, str):
                    raise TypeError("Post value for multiply button mut be defined")
                self.display = str(int(self.display) * int(button.post_value))
            case Action.Divide:
                if not isinstance(button.post_value, str):
                    raise TypeError("Post value for divide button mut be defined")
                self.display = str(int(self.display) // int(button.post_value))
            case Action.Replace:
                if not isinstance(button.pre_value, str):
                    raise TypeError("Pre value for replace button mut be defined")
                if not isinstance(button.post_value, str):
                    raise TypeError("Post value for replace button mut be defined")
                self.display = self.display.replace(button.pre_value, button.post_value)
            case Action.Octogonal:
                self.display = oct(int(self.display))[2:]
            case Action.Delete:
                if len(self.display) > 1:
                    self.display = self.display[:-1]
                else:
                    self.display = "0"

    def reach_all_values(
        self,
        current_iteration: int = 1,
        max_iteration: int = 3,
        buttons_pressed: tuple[Button, ...] = (),
    ) -> None:
        current_display_state = self.display
        current_bussons_pressed = buttons_pressed

        if current_iteration > max_iteration:
            return

        for b in self.buttons:
            self.press_button(b)
            buttons_pressed = (*buttons_pressed, b)
            self.reachable_values.append(
                ReachableState(
                    display_value=self.display, buttons_pressed=buttons_pressed
                )
            )
            self.reach_all_values(current_iteration + 1, max_iteration, buttons_pressed)

            self.display = current_display_state
            buttons_pressed = current_bussons_pressed

    def reach_all_values_infinite(
        self,
        max_digits: int = 4,
    ) -> None:
        start_display_value = self.display
        seen = {start_display_value}
        queue: deque[tuple[str, tuple[Button, ...]]] = deque(
            [(start_display_value, ())]
        )
        self.reachable_values = []

        while queue:
            display, presses = queue.popleft()
            for b in self.buttons:
                self.display = display
                self.press_button(b)
                if self.display in seen or len(self.display) > max_digits:
                    continue
                seen.add(self.display)
                new_presses = (*presses, b)
                self.reachable_values.append(
                    ReachableState(
                        display_value=self.display, buttons_pressed=new_presses
                    )
                )
                queue.append((self.display, new_presses))

    def get_obtainable_values(self, max_iteration: int = 3) -> tuple[list[int], int]:
        self.reset()
        self.reach_all_values(max_iteration=max_iteration)
        all_unique_outcomes = sorted(
            set(int(x.display_value) for x in self.reachable_values)
        )
        # print(f"All unique_outcomes: {all_unique_outcomes}")
        sum_of_unique = sum(all_unique_outcomes)
        # print(f"Sum of all obtainable: {sum_of_unique}")
        return all_unique_outcomes, sum_of_unique

    def get_obtainable_values_infinite(self, max_digits:int = 4) -> tuple[list[int], int]:
        self.reset()
        self.reach_all_values_infinite(max_digits=max_digits)
        all_unique_outcomes = sorted(
            set(int(x.display_value) for x in self.reachable_values)
        )
        sum_of_unique = sum(all_unique_outcomes)
        return all_unique_outcomes, sum_of_unique
