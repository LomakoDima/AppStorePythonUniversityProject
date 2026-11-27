from data_structures import category_stats
from sorting import selection_sort
from searching import linear_search, binary_search, recursive_search
from recursion import forecast, forecast_loop, most_downloaded
from models import App, PaidApp, AppStore
from file import load_apps
from optimization import optimized_missing_ids

apps = [
    (1, "Telegram", "Social", 4.5, 15000, 0),
    (2, "Minecraft", "Games", 4.8, 12000, 6.99),
    (3, "Spotify", "Music", 4.6, 18000, 0)
]


def run_tests():
    stats = category_stats(apps)
    assert stats["Social"] == 15000
    print("Data structures: OK")
    data = apps.copy()
    selection_sort(data)
    assert data[0][0] == 2
    print("Sorting: OK")

    result, count = linear_search(apps, "Spotify")
    assert result == [apps[2]]
    print("Linear search: OK")

    result, count = binary_search(apps, 2)
    assert result == apps[1]
    print("Binary search: OK")

    result, count = recursive_search(apps, 2, 0, 2)
    assert result == apps[1]
    print("Recursive search: OK")

    assert forecast(1000, 5) == forecast_loop(1000, 5)
    print("Forecast: OK")

    assert most_downloaded(apps, 2) == apps[2]
    print("Most downloaded: OK")

    app = PaidApp(1, "Game", "Games", 4.5, 100, 5)
    assert app.revenue() == 500

    store = AppStore()
    store.add(app)
    assert store.find(1) == app
    print("OOP: OK")

    loaded = load_apps("test_apps.txt", "test_errors.log")
    assert loaded is not None
    assert len(loaded.apps) == 1
    print("File handling: OK")

    assert optimized_missing_ids([], 3) == [1, 2, 3]

    assert optimized_missing_ids([1], 3) == [2, 3]

    assert optimized_missing_ids([1, 1, 3], 3) == [2]

    print("Optimization: OK")

    print("\nAll tests passed")