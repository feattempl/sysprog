import heapq

class KthLargest:
    def __init__(self, k: int, nums: list[int]):
        self.k = k
        # min-heap размера k с k наибольшими элементами
        self.heap = nums[:]
        heapq.heapify(self.heap)
        while len(self.heap) > k:
            heapq.heappop(self.heap)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]

# Воспроизведение примера с входными списками
def run(commands, args):
    out = []
    obj = None
    for cmd, arg in zip(commands, args):
        if cmd == "KthLargest":
            obj = KthLargest(arg[0], arg[1])
            out.append(None)
        elif cmd == "add":
            out.append(obj.add(arg[0]))
    return out

commands = ["KthLargest", "add", "add", "add", "add", "add"]
args = [[3, [4, 5, 8, 2]], [3], [5], [10], [9], [4]]
print(run(commands, args))  # [None, 4, 5, 5, 8, 8]

commands2 = ["KthLargest", "add", "add", "add", "add"]
args2 = [[4, [7, 7, 7, 7, 8, 3]], [2], [10], [9], [9]]
print(run(commands2, args2))  # [None, 7, 7, 7, 8]