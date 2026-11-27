import random

def selection_sort(apps):
    comparisons = 0
    swaps = 0

    for i in range(len(apps) - 1):
        best = i

        for j in range(i + 1, len(apps)):
            comparisons += 1

            if apps[j][3] > apps[best][3]:
                best = j

            elif apps[j][3] == apps[best][3]:
                if apps[j][4] > apps[best][4]:
                    best = j

        if best != i:
            apps[i], apps[best] = apps[best], apps[i]
            swaps += 1

    return comparisons, swaps

def test_sorting():
    for size in [10, 100, 1000]:
        apps = []

        for i in range(size):
            rating = round(random.uniform(0, 5), 1)
            downloads = i * 100 + random.randint(0, 99)

            apps.append((i + 1, "App", "Games", rating, downloads, 0))

        expected = sorted(apps, key=lambda app: (app[3], app[4]), reverse=True)

        comparisons, swaps = selection_sort(apps)

        print("Size:", size)
        print("Comparisons:", comparisons)
        print("Swaps:", swaps)
        print("Correct:", apps == expected)