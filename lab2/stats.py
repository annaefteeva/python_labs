
class StationStats:
    def __init__(self):
        self._min = None
        self._max = None
        self._total = 0
        self._count = 0

    def update(self, value):
        if self._count == 0:
            self._min = value
            self._max = value
        else:
            if value < self._min:
                self._min = value
            if value > self._max:
                self._max = value

        self._total += value
        self._count += 1

    def merge(self, other):
        if other.count == 0:
            return

        if self._count == 0:
            self._min = other.min
            self._max = other.max
        else:
            self._min = min(self._min, other.min)
            self._max = max(self._max, other.max)

        self._total += other._total
        self._count += other.count

    @property
    def min(self):
        return self._min

    @property
    def max(self):
        return self._max

    @property
    def mean(self):
        if self._count == 0:
            return 0
        return self._total / self._count

    @property
    def count(self):
        return self._count

    def __repr__(self):
        return (
            f"{self.min / 10:.1f};"
            f"{self.mean / 10:.1f};"
            f"{self.max / 10:.1f}"
        )
