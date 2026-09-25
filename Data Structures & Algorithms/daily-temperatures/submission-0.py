import heapq
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        heap = []
        heapq.heappush(heap, ( temperatures[0], 0))
        for i in range(1, len(temperatures)):
            while heap and temperatures[i] > heap[0][0]:
                    val, index = heapq.heappop(heap)
                    result[index] = i - index
            heapq.heappush(heap, (temperatures[i] , i))

        return result
            
        