class MedianFinder:

    def __init__(self):
        self.elements = []
        self.length = 0

    def addNum(self, num: int) -> None:
        left = 0
        right = self.length

        # Find the insertion position.
        while left < right:
            middle = left + (right - left) // 2

            if self.elements[middle] < num:
                left = middle + 1
            else:
                right = middle

        self.elements.insert(left, num)
        self.length += 1

    def findMedian(self) -> float:
        n = self.length

        if n == 0:
            return None

        middle = n // 2

        if n % 2 == 1:
            return float(self.elements[middle])

        return (self.elements[middle - 1] + self.elements[middle]) / 2.0