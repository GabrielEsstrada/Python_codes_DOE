import random, time, csv
from statistics import mean

# ---------- Sorting algorithms ----------
def bubble_sort(a):
    a = a[:]
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(0, n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a

def selection_sort(a):
    a = a[:]
    n = len(a)
    for i in range(n - 1):
        m = i
        for j in range(i + 1, n):
            if a[j] < a[m]:
                m = j
        a[i], a[m] = a[m], a[i]
    return a

def insertion_sort(a):
    a = a[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

def merge_sort(a):
    a = a[:]
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    out.extend(left[i:]); out.extend(right[j:])
    return out

def quick_sort(a):
    a = a[:]
    if len(a) <= 1:
        return a
    pivot = a[len(a)//2]
    left  = [x for x in a if x < pivot]
    mid   = [x for x in a if x == pivot]
    right = [x for x in a if x > pivot]
    return quick_sort(left) + mid + quick_sort(right)

def heap_sort(a):
    a = a[:]
    n = len(a)

    def heapify(n, i):
        largest = i
        l = 2*i + 1
        r = 2*i + 2
        if l < n and a[l] > a[largest]:
            largest = l
        if r < n and a[r] > a[largest]:
            largest = r
        if largest != i:
            a[i], a[largest] = a[largest], a[i]
            heapify(n, largest)

    for i in range(n//2 - 1, -1, -1):
        heapify(n, i)
    for i in range(n-1, 0, -1):
        a[0], a[i] = a[i], a[0]
        heapify(i, 0)
    return a

ALGS = {
    "Bubble": bubble_sort,
    "Selection": selection_sort,
    "Insertion": insertion_sort,
    "Merge": merge_sort,
    "Quick": quick_sort,
    "Heap": heap_sort
}

def time_sort(func, base_array, repeats=5):
    func(base_array[:50])              # warm-up
    ref = sorted(base_array)
    times = []
    for _ in range(repeats):
        arr = base_array[:]
        t0 = time.perf_counter()
        out = func(arr)
        t1 = time.perf_counter()
        if out != ref:
            raise RuntimeError("Sort failed")
        times.append((t1 - t0) * 1000.0)
    return mean(times)

def run_rcbd_csv(path="part2_rcbd.csv", sizes=(400, 800, 1200, 1600), seed=123, repeats=5):
    rng = random.Random(seed)
    rows = []
    for n in sizes:  # blocks
        base = [rng.randint(0, 10**6) for _ in range(n)]
        alg_list = list(ALGS.keys())
        rng.shuffle(alg_list)  # randomize within block
        for alg in alg_list:
            ms = time_sort(ALGS[alg], base, repeats=repeats)
            rows.append({"Time_ms": ms, "Algorithm": alg, "BlockSize": n})

    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["Time_ms", "Algorithm", "BlockSize"])
        w.writeheader()
        w.writerows(rows)

    print("Wrote:", path, "| rows:", len(rows))

# Run it
run_rcbd_csv()
