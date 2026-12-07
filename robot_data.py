from dataclasses import dataclass
import math

class Vector2:
    def __init__(self, x: float, y: float) -> None:
        self.x, self.y = x, y

    def __add__(self, other: "Vector2") -> "Vector2":
        return Vector2(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Vector2") -> "Vector2":
        return Vector2(0.0, 0.0)  # TODO: 뺄셈

    def __abs__(self) -> float:
        return math.hypot(self.x, self.y)

    def __repr__(self) -> str:
        return f"Vector2({self.x:.2f}, {self.y:.2f})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector2):
            return NotImplemented
        return False  # TODO: 동등 비교

class SensorBuffer:
    def __init__(self, size: int) -> None:
        if size < 1:
            raise ValueError("size는 양의 정수입니다.")
        self._size = size
        self._values: list[float] = []

    def push(self, value: float) -> None:
        self._values.append(value)
        pass  # TODO: 최대 길이 유지

    @property
    def mean(self) -> float:
        return 0.0  # TODO: 빈 버퍼와 평균

    def __len__(self) -> int:
        return 0  # TODO: 길이

@dataclass
class RobotState:
    x: float
    y: float
    heading: float
    battery: float = 100.0
