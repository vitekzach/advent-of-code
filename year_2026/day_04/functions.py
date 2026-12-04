TO_PRINT = True
GREEN = "\033[32m"
GREEN_BOLD = "\033[1;32m"
RESET = "\033[0m"


class BarcodeAnalyzer:
    def __init__(self) -> None:
        self.reset()
        self.replace_unknown = 'r'

    def reset(self) -> None:
        self.instructions = 0

    def analyze_barcode(self, barcode: str) -> int:
        for i in range(1, len(barcode)+1):
            # print(f"Searching for length {i}")
            pattern = ""
            for j in range(i):
                unique = barcode[j::i]
                unique_set = set(unique.replace('?', ''))
                # print(f"For length {i} and {j}-th positions are: {unique}")
                if len(unique_set) == 1:
                    # print("\tGood candidate")
                    pattern += unique.replace('?', '')[0]
                elif len(unique_set) == 0:
                    # print("\tThis position is fully up me")
                    pattern += self.replace_unknown
                else:
                    # print("\tNot good candidate, skipping")
                    break

            if len(pattern) == i:
                # print(f"Pattern {pattern} of length {len(pattern)} found!")
                self.instructions += len(pattern)
                return len(pattern)

        raise RuntimeError("Couldn't compute pattern")
                
