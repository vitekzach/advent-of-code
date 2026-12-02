from collections import Counter


class Robot:
    def __init__(self, pattern: str = "roygbv") -> None:
        self.pattern = pattern
        self.pattern_length = len(pattern)
        self.default_position = "r"
        self.reset()

    def reset(self) -> None:
        self.current_position = self.get_position_index(self.default_position)
        self.distance_traveled = 0

    def get_position_index(self, position: str) -> int:
        return self.pattern.index(position)

    def calculate_target_distance(self, target: str) -> tuple[int, int]:
        new_position_index = self.get_position_index(target)

        if new_position_index <= self.current_position:
            new_position_index_shifted = new_position_index + self.pattern_length
        else:
            new_position_index_shifted = new_position_index

        distance_traveled = new_position_index_shifted - self.current_position

        return distance_traveled, new_position_index

    def move_robot(self, target: str) -> int:
        distance_traveled, new_position_index = self.calculate_target_distance(target)
        self.distance_traveled += distance_traveled
        self.current_position = new_position_index

        print(
            f"Robot traveled {distance_traveled} steps, new position: {new_position_index}"
        )

        return distance_traveled

    def get_sorted_distances(self, targets: str) -> list[tuple[str, int, int]]:
        counts = Counter(targets)
        unique_letters = counts.keys()
        distances = [
            (x, self.calculate_target_distance(x)[0], counts[x]) for x in unique_letters
        ]
        distances = sorted(distances, key=lambda x: -x[1])
        return distances

    def maximize_travel(self, targets: str) -> str:
        new_path = ""

        while targets:
            distances = self.get_sorted_distances(targets)
            furthest_letter = distances[0][0]
            furthest_letter_count = distances[0][2]

            for i in range(furthest_letter_count):
                print(f"Move {i}/{furthest_letter_count} for letter {furthest_letter}")
                self.move_robot(furthest_letter)
                new_path += furthest_letter

            targets = targets.replace(furthest_letter, "")
        return new_path
