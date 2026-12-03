import heapq
from collections import defaultdict
counts = defaultdict(int)
with open("input.txt") as file:
    while line := file.readline():
        counts[int(line)] += 1
final = []
for value, count in counts.items():
    final.append((count, value))

heap = final[:]
heapq.heapify(heap)
smallest_3 = [heapq.heappop(heap)[1] for _ in range(3)]
heap = [(-count, value) for (count, value) in final]
heapq.heapify(heap)
biggest_3 = [heapq.heappop(heap)[1] for _ in range(3)]

#part1
print(biggest_3[0] * biggest_3[1] * biggest_3[2])
#part2
print(smallest_3[0] * smallest_3[1] * smallest_3[2])
