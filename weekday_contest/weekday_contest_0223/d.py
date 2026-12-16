import heapq

q = int(input())
min_heap = list()
max_heap = list()
popped = set()

a, b = 1, 0

for i in range(q):
    query = list(map(int, input().split()))
    if query[0] == 1:
        x = a * (query[1] - b)
        heapq.heappush(min_heap, (x, i))
        heapq.heappush(max_heap, (-x, i))
    elif query[0] == 2:
        a *= -1
        b = 2 * query[1] - b
    else:
        x = None
        index = None
        if a == 1:
            while True:
                x, index = heapq.heappop(min_heap)
                if (x, index) not in popped:
                    break
        else:
            while True:
                x, index = heapq.heappop(max_heap)
                x *= -1
                if (x, index) not in popped:
                    break
        popped.add((x, index))
        popped.add((-x, index))

        print(a * x + b)
