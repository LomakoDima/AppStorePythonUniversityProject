from data_structures import show_data, category_stats
from sorting import selection_sort, test_sorting
from searching import linear_search, binary_search, recursive_search, test_searching
from recursion import forecast, most_downloaded, test_recursion
from models import create_store
from file import load_apps, save_apps, save_top_charts
from optimization import optimized_missing_ids, test_optimization
from tests import run_tests

apps = [
    (1, "Telegram", "Social", 4.5, 15000, 0),
    (2, "Minecraft", "Games", 4.8, 12000, 6.99),
    (3, "Spotify", "Music", 4.6, 18000, 0),
    (4, "Discord", "Social", 4.3, 9000, 0),
    (5, "Terraria", "Games", 4.9, 7000, 4.99),
    (6, "Shazam", "Music", 4.7, 6000, 0),
    (7, "Notion", "Productivity", 4.7, 25000, 0),
    (8, "Duolingo", "Education", 4.6, 32000, 0),
    (9, "Calculator", "Utilities", 4.2, 8000, 0),
    (10, "Stardew Valley", "Games", 4.9, 14000, 4.99),
    (11, "YouTube Music", "Music", 4.4, 45000, 0),
    (12, "FluentFlow", "Music", 4.7, 12000, 0)
]

while True:
    print("\n1. Data structures")
    print("2. Sorting")
    print("3. Test sorting")
    print("4. Searching")
    print("5. Recursion")
    print("6. Test searching")
    print("7. Test recursion")
    print("8. OOP")
    print("9. Files")
    print("10. Optimization")
    print("11. Run tests")
    print("0. Exit")

    choice = input("Choose: ")

    if choice == "1":
        show_data(apps)
        category_stats(apps)

    elif choice == "2":
        data = apps.copy()
        comparisons, swaps = selection_sort(data)

        for app in data:
            print(app)

        print("Comparisons:", comparisons)
        print("Swaps:", swaps)

    elif choice == "3":
        test_sorting()


    elif choice == "4":
        word = input("Enter app name: ")
        result, comparisons = linear_search(apps, word)
        print(result)
        print("Comparisons:", comparisons)
        app_id = int(input("Enter app ID: "))
        print("Binary:", binary_search(apps, app_id))
        print("Recursive:", recursive_search(
            apps, app_id, 0, len(apps) - 1
        ))

    elif choice == "5":
        months = int(input("Enter months: "))
        for app in apps:
            print(app[1], round(forecast(app[4], months)))
        print("Most downloaded:")
        print(most_downloaded(apps, len(apps) - 1))

    elif choice == "6":
        test_searching()

    elif choice == "7":
        test_recursion()

    elif choice == "8":
        store = create_store(apps)

        for app in store.apps.values():
            print(app)
            print("Revenue:", app.revenue())

        app = store.find(2)
        app.update_version("2.0")
        app.add_rating(5)

        print("New version:", app._version)
        print("New rating:", app._rating)

        print("Free apps:")
        for app in store.free_apps():
            print(app)

        print("Top games:")
        for app in store.top_charts("Games", 3):
            print(app)

        store.remove(6)
        print("Removed app:", store.find(6))

    elif choice == "9":
        store = create_store(apps)

        save_apps(store.records(), "apps.txt")

        loaded = load_apps()

        if loaded is not None:
            for app in loaded.apps.values():
                print(app)

            save_top_charts(loaded)

    elif choice == "10":
        app_ids = [1, 2, 4, 6, 8]

        print("IDs:", app_ids)
        print("Missing:", optimized_missing_ids(app_ids, 10))

        test_optimization()

    elif choice == "11":
        run_tests()

    elif choice == "0":
        break



    else:
        print("Invalid choice")