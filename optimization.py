import time

def find_missing_app_ids(app_ids, n):
    missing = []

    for k in range(1, n + 1):
        if k not in app_ids:
            missing.append(k)

    return missing

def optimized_missing_ids(app_ids, n):
    missing = []
    ids = set(app_ids)

    for k in range(1, n + 1):
        if k not in ids:
            missing.append(k)

    return missing

def test_optimization():
    for size in [1000, 2000, 5000]:
        app_ids = list(range(1, size + 1))
        app_ids[-1] = 1

        start = time.perf_counter()
        result1 = find_missing_app_ids(app_ids, size)
        end = time.perf_counter()

        print("\nSize:", size)
        print("Original time:", end - start)

        start = time.perf_counter()
        result2 = optimized_missing_ids(app_ids, size)
        end = time.perf_counter()

        print("Optimized time:", end - start)
        print("Same result:", result1 == result2)