import heapq
import sys

input = sys.stdin.readline


def read_ints():
    return map(int, input().strip().split())


passengers, planes = map(int, input().split())
seats = list(map(int, input().split()))

# Min cost: standard min-heap
min_heap = seats[:]
heapq.heapify(min_heap)

min_cost = 0
for _ in range(passengers):
    s = heapq.heappop(min_heap)
    min_cost += s
    if s > 1:
        heapq.heappush(min_heap, s - 1)

# Max cost: negate values to simulate a max-heap
max_heap = [-s for s in seats]
heapq.heapify(max_heap)

max_cost = 0
for _ in range(passengers):
    s = -heapq.heappop(max_heap)
    max_cost += s
    if s > 1:
        heapq.heappush(max_heap, -(s - 1))

print(max_cost, min_cost)


"""
Codeforces 218B - Airport (Bucket Approach, O(m + max(a_i)) time & space)

CORE RULE:
    A plane with `s` empty seats sells its tickets in DESCENDING order:
    s, s - 1, s - 2, ..., 1. Buying a ticket makes that plane CHEAPER,
    and you CANNOT access the cheaper seats without buying the expensive ones first.

BUCKET SETUP:
    buckets[s] = number of planes that start with exactly `s` empty seats.
    We build this array once and never mutate it:
        - Walk FORWARD  (1 -> max_s) for min_cost
        - Walk BACKWARD (max_s -> 1) for max_cost

----------------------------------------------------------------------
1. MIN COST (Vertical Draining: 1 -> max_s)
----------------------------------------------------------------------
Intuition:
    Always pick the plane with the fewest seats. Buying a ticket drops its
    price even further, so it stays the cheapest plane all the way down to 0.
    Therefore, we drain each smallest plane COMPLETELY before touching the next.

Chunking math at bucket `s` (where `cnt = buckets[s]` planes have `s` seats):
  - Draining 1 full plane uses `s` passengers and costs: s * (s + 1) // 2.
  - Number of full planes we can empty at once:
        full = min(cnt, p // s)
    (Using `p // s`, NOT `p`, because each full plane consumes `s` passengers.)
  - Add `full * (s * (s + 1) // 2)` to min_cost and subtract `full * s` from `p`.
  - If `p == 0`, we are done.
  - Otherwise, check `if full < cnt`:
      * If full == cnt: we ran out of size-s planes, so move on to s + 1.
      * If full < cnt: we STILL have an untouched size-s plane left, and
        remaining `p` is guaranteed < s. Seat all remaining `p` passengers
        on that one plane and break.
  - Cost for those remaining `p` passengers on a size-s plane (top `p` tickets:
    s, s-1, ..., s-p+1):
        left = s - p
        cost = (s * (s + 1) // 2) - (left * (left + 1) // 2)
    (Equivalently: p * (2 * s - p + 1) // 2.)

----------------------------------------------------------------------
2. MAX COST (Horizontal Sweeping: max_s -> 1)
----------------------------------------------------------------------
Intuition:
  Always pick the plane with the most seats. Since buying drops its price,
  we spread tickets horizontally across all planes tied at the highest price
  before stepping down to price `s - 1`.

Suffix-sum trick (`active_planes`):
  - Every plane starting with >= s seats offers a ticket at price `s`.
  - As `s` steps down from max_s to 1, `active_planes += buckets[s]` keeps
    the exact count of planes currently offering price `s` (no bucket shifting
    or mutating `buckets` needed).
  - Sell `take = min(p, active_planes)` tickets at price `s`, add `take * s`,
    subtract `take` from `p`, and break when `p == 0`.

----------------------------------------------------------------------
EDGE CASES:
    - Total seats == n: max_cost == min_cost (every seat on every plane is sold).
  - p < smallest plane size: `full` is 0, `full < cnt` triggers immediately on
    the first non-empty bucket and takes only its top `p` seats.
  - Skipping a smaller plane to fully drain a larger plane (e.g. seats=[3, 4],
    n=4) can at best tie (10 vs 10), never strictly beat draining smallest first.
  - Output order: problem asks for `max_cost` FIRST, then `min_cost`.

----------------------------------------------------------------------
GOTCHAS / WHAT TRIPPED ME UP:
  1. Misreading price direction: thought tickets went UP (1 -> s) instead of
     DOWN (s -> 1), which flipped min (vertical) and max (horizontal).
  2. Mixing up `cnt` and `s`: `buckets[s]` is the NUMBER OF PLANES, not the
     number of seats on a plane.
  3. Partial plane sum bug: using `p * (p + 1) // 2` sums the BOTTOM `p` seats
     (1..p) instead of the TOP `p` seats (s down to s-p+1). Always subtract
     the `left = s - p` unsold seats from the full triangular sum.
  4. Why `p // s` and `full < cnt`: `p // s` counts whole planes we can fill
     (since each takes `s` people), and `full < cnt` distinguishes "no more
     size-s planes left, go to s+1" from "size-s plane still available for
     the leftover p < s passengers, finish here".
"""

"""
passangers, planes = read_ints()
seats = list(read_ints())

max_s = max(seats)
buckets = [0] * (max_s + 1)
for s in seats:
    buckets[s] += 1

# Minimum cost: walk forward 1 -> max_s (drain vertically)
min_cost = 0
p = passangers
for s in range(1, max_s + 1):
    cnt = buckets[s]
    if cnt == 0:
        continue

    full = min(cnt, p // s)
    min_cost += full * (s * (s + 1) // 2)
    p -= full * s

    if p == 0:
        break
    if full < cnt:
        # Leftover p passengers (guaranteed p < s) board one more size-s plane
        left = s - p
        min_cost += (s * (s + 1) // 2) - (left * (left + 1) // 2)
        break

# Maximum cost: walk backward max_s -> 1 (sweep horizontally via suffix sum)
max_cost = 0
p = passangers
active_planes = 0
for s in range(max_s, 0, -1):
    cnt = buckets[s]
    active_planes += cnt

    take = min(p, active_planes)
    max_cost += take * s
    p -= active_planes
    if p <= 0:
        break

print(max_cost, min_cost)
"""
