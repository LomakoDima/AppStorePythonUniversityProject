import time

def forecast(downloads, months):
    if months <= 0:
        return downloads

    return forecast(downloads, months - 1) * 1.15


def forecast_loop(downloads, months):
    for i in range(months):
        downloads = downloads * 1.15

    return downloads


def most_downloaded(apps, index):
    if index < 0:
        return None

    if index == 0:
        return apps[0]

    best = most_downloaded(apps, index - 1)

    if apps[index][4] > best[4]:
        return apps[index]

    return best

def test_recursion():
    start = time.perf_counter()
    result = forecast(1000, 12)
    end = time.perf_counter()

    print("Recursive:", result)
    print("Time:", end - start)

    start = time.perf_counter()
    result = forecast_loop(1000, 12)
    end = time.perf_counter()

    print("Iterative:", result)
    print("Time:", end - start)

    try:
        forecast(1000, 10000)

    except RecursionError:
        print("Recursion limit exceeded")