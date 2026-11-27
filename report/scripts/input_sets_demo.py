"""Report helper (not part of AppStore Manager).

Runs the unchanged project functions on three different sets of input
data. The main catalog in main.py is only read (with ast), never changed.
Temporary files are written to the current working directory.

Usage: python -B input_sets_demo.py <project_dir>
"""
import ast
import os
import sys

project_dir = os.path.abspath(sys.argv[1])
sys.path.insert(0, project_dir)

from data_structures import category_stats
from sorting import selection_sort
from searching import linear_search, binary_search, recursive_search
from recursion import forecast, most_downloaded
from models import create_store
from file import load_apps
from optimization import optimized_missing_ids


def read_main_catalog():
    """Read the apps list from main.py without running the menu."""
    with open(os.path.join(project_dir, "main.py")) as file:
        tree = ast.parse(file.read())
    for node in tree.body:
        if isinstance(node, ast.Assign) and node.targets[0].id == "apps":
            return ast.literal_eval(node.value)


SETS = {
    "Set 1 - main catalog from main.py (12 apps)": (
        read_main_catalog(), "music", 11, 99),
    "Set 2 - small catalog (3 apps)": ([
        (1, "Telegram", "Social", 4.5, 15000, 0),
        (2, "Minecraft", "Games", 4.8, 12000, 6.99),
        (3, "Spotify", "Music", 4.6, 18000, 0),
    ], "craft", 2, 4),
    "Set 3 - new temporary catalog with equal ratings (5 apps)": ([
        (1, "Photo Lab", "Photo", 4.0, 500, 0),
        (2, "Chess Pro", "Games", 4.5, 900, 2.99),
        (3, "Photo Editor", "Photo", 4.5, 1200, 0),
        (4, "Weather Now", "Weather", 3.9, 3000, 0),
        (5, "Chess Kids", "Games", 4.5, 900, 0),
    ], "photo", 5, 0),
}

for title, (apps, word, found_id, missing_id) in SETS.items():
    print("=" * 60)
    print(title)
    print("=" * 60)

    print("[Task 1] Downloads by category:", category_stats(apps))

    data = apps.copy()
    comparisons, swaps = selection_sort(data)
    expected = sorted(apps, key=lambda app: (app[3], app[4]), reverse=True)
    print("[Task 2] Sorted IDs:", [app[0] for app in data])
    print("[Task 2] Comparisons:", comparisons, "Swaps:", swaps,
          "Same as sorted():", data == expected)

    result, count = linear_search(apps, word)
    print("[Task 3] Linear search '" + word + "':",
          [app[1] for app in result], "checked:", count)
    for target in (found_id, missing_id):
        print("[Task 3] ID", target, "binary:", binary_search(apps, target),
              "recursive:", recursive_search(apps, target, 0, len(apps) - 1))

    first = apps[0]
    print("[Task 4] Forecast for", first[1], "after 3 months:",
          round(forecast(first[4], 3), 2))
    print("[Task 4] Most downloaded:", most_downloaded(apps, len(apps) - 1))

    store = create_store(apps)
    print("[Task 5] Free apps:", [str(app) for app in store.free_apps()])
    print("[Task 5] Top 2:", store.top_charts(None, 2))

    print("[Task 7] Missing IDs up to", len(apps) + 2, ":",
          optimized_missing_ids([app[0] for app in apps], len(apps) + 2))
    print()

print("=" * 60)
print("[Task 6] Loading a temporary file with valid and invalid lines")
print("=" * 60)
with open("temp_apps.txt", "w") as file:
    file.write("1;Photo Lab;Photo;4.0;500;0\n")
    file.write("2;Chess Pro;Games;4.5;900;2.99\n")
    file.write("3;Broken;Games;7.5;100;0\n")
    file.write("4;No downloads;Games;4.0;many;0\n")
    file.write("5;Too;few;fields\n")
store = load_apps("temp_apps.txt", "temp_errors.log")
print("Loaded apps:", [str(app) for app in store.apps.values()])
with open("temp_errors.log") as file:
    print("Lines written to temp_errors.log:")
    print(file.read(), end="")
print("Missing file:", load_apps("no_such_file.txt", "temp_errors2.log"))
