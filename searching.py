def linear_search(apps, word):
    result = []
    comparisons = 0

    for app in apps:
        comparisons += 1

        if word.lower() in app[1].lower():
            result.append(app)

    return result, comparisons


def binary_search(apps, app_id):
    left = 0
    right = len(apps) - 1
    comparisons = 0

    while left <= right:
        mid = (left + right) // 2
        comparisons += 1

        if apps[mid][0] == app_id:
            return apps[mid], comparisons

        elif apps[mid][0] < app_id:
            left = mid + 1

        else:
            right = mid - 1

    return None, comparisons


def recursive_search(apps, app_id, left, right):
    if left > right:
        return None, 0

    mid = (left + right) // 2

    if apps[mid][0] == app_id:
        return apps[mid], 1

    elif apps[mid][0] < app_id:
        result, comparisons = recursive_search(
            apps, app_id, mid + 1, right
        )

    else:
        result, comparisons = recursive_search(
            apps, app_id, left, mid - 1
        )

    return result, comparisons + 1

def test_searching():
    for size in [1000, 10000, 100000]:
        apps = []

        for i in range(size):
            apps.append((i + 1, "App " + str(i + 1),
                         "Games", 4.5, 1000, 0))

        print("\nSize:", size)

        for target in [size, size + 1]:
            result, linear_count = linear_search(
                apps, "App " + str(target)
            )

            result, binary_count = binary_search(apps, target)

            result, recursive_count = recursive_search(
                apps, target, 0, len(apps) - 1
            )

            print("Target:", target)
            print("Linear:", linear_count)
            print("Binary:", binary_count)
            print("Recursive:", recursive_count)