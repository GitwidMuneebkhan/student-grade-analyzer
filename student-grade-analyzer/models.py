from dataclasses import dataclass


@dataclass
class Student:
    name: str
    scores: dict[str, float]

    def average(self) -> float:
        if not self.scores:
            return 0.0
        return sum(self.scores.values()) / len(self.scores)

    def highest_subject(self) -> str:
        return max(self.scores, key=self.scores.get)

    def lowest_subject(self) -> str:
        return min(self.scores, key=self.scores.get)
