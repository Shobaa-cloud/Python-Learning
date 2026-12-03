import sys
import heapq
from bisect import insort


def ev_charging(data):
    it = iter(data.split())
    m, k = int(next(it)), int(next(it))
    level = {"A": 1, "F": 2, "P": 3, "V": 4, "N": 5}

    free_from = [0] * (k + 1)           # charger c is free when time >= free_from[c]
    slots = [[] for _ in range(k + 1)]  # bookings of charger c: (start, length, arrival)
    comers = {}                         # time -> walk-in vehicles arriving at that time
    clock = []                          # heap of the only times when something can change

    for _ in range(m):
        vid, kind = int(next(it)), next(it)
        arr, need, patience = int(next(it)), int(next(it)), int(next(it))
        ch, at = int(next(it)), int(next(it))
        if ch == -1:
            # tuple order = selection order: level, then arrival, then id
            comers.setdefault(arr, []).append((level[kind], arr, vid, need, arr + patience))
            heapq.heappush(clock, arr)
            heapq.heappush(clock, arr + patience)
        else:
            slots[ch].append((at, need, arr))
            heapq.heappush(clock, at)

    for s in slots:
        s.sort()
    nxt = [0] * (k + 1)                 # index of the first booking not started yet

    queue = []                          # waiting walk-ins, always kept sorted
    worst = 0
    gone = 0
    last = -1

    while clock:
        t = heapq.heappop(clock)
        if t == last:
            continue
        last = t

        # Step 1 happens by itself: free_from[c] <= t means charger c is free.

        # Step 2: walk-ins arriving now join the waiting list.
        for v in comers.get(t, ()):
            insort(queue, v)

        # Step 3: bookings that start now take their charger.
        for c in range(1, k + 1):
            if nxt[c] < len(slots[c]) and slots[c][nxt[c]][0] == t:
                start, length, arr = slots[c][nxt[c]]
                nxt[c] += 1
                free_from[c] = t + length
                heapq.heappush(clock, t + length)
                worst = max(worst, t - arr)

        # Step 4: each free charger takes the best waiting vehicle that fits.
        for c in range(1, k + 1):
            if free_from[c] > t or not queue:
                continue
            limit = slots[c][nxt[c]][0] if nxt[c] < len(slots[c]) else float("inf")
            for pos, v in enumerate(queue):
                if t + v[3] <= limit:
                    queue.pop(pos)
                    free_from[c] = t + v[3]
                    heapq.heappush(clock, t + v[3])
                    worst = max(worst, t - v[1])
                    break

        # Step 5: walk-ins whose deadline is now give up.
        stay = [v for v in queue if v[4] > t]
        gone += len(queue) - len(stay)
        queue = stay

    return f"{worst} {gone}"


if __name__ == "__main__":
    print(ev_charging(sys.stdin.read()), end="")
