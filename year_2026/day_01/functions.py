from collections import Counter


class Inventory:
    def __init__(self, ids: list[int]) -> None:
        self.ids = ids
        self.counter = Counter(self.ids)

    def get_top_n(self, n: int | None) -> list[tuple[int, int]]:
        most_common = self.counter.most_common(n)
        if n is not None:
            print(f"Most {n} common: {most_common}")
        return most_common

    def get_top_n_multiplied(self, n: int | None) -> int:
        most_common = self.get_top_n(n)
        mult = 1
        for i in most_common:
            mult *= i[0]

        print(f"Multiplied {n} common: {mult}")
        return mult
        
    def get_bottom_n_multiplied(self, n: int) -> int:
        all_counts = self.get_top_n(None)

        bottom_n = all_counts[-n:]
        print(f"Least {n} common: {bottom_n}")
        
        mult = 1
        for i in bottom_n:
            mult *= i[0]

        print(f"Multiplied {n} least common: {mult}")
        return mult