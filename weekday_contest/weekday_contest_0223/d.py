import heapq

q = int(input())
min_heap = list()
max_heap = list()
popped = set()

a, b = 1, 0

for i in range(q):
    query = list(map(int, input().split()))
    if query[0] == 1:
        v = a * (query[1] - b)
        heapq.heappush(min_heap, (v, i))
        heapq.heappush(max_heap, (-v, i))
    elif query[0] == 2:
        a *= -1
        b = 2 * query[1] - b
    else:
        heap = min_heap if a == 1 else max_heap
        while heap[0][1] in popped:
            heapq.heappop(heap)

        v, index = heapq.heappop(heap)
        popped.add(index)

        print(v + b)
