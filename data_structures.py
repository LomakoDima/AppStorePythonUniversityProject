def show_data(apps):
    catalog = {}
    categories = set()

    for app in apps:
        catalog[app[0]] = app
        categories.add(app[2])

    print("Catalog:", catalog)
    print("Categories:", categories)

    phone_a = {1, 2, 3}
    phone_b = {2, 3, 4}
    recommended = {2, 4, 5, 6}

    print("Common apps:", phone_a & phone_b)
    print("Recommended apps:", recommended - phone_a)


def category_stats(apps):
    downloads = {}
    ratings = {}
    counts = {}

    for app in apps:
        category = app[2]

        if category not in downloads:
            downloads[category] = 0
            ratings[category] = 0
            counts[category] = 0

        downloads[category] += app[4]
        ratings[category] += app[3]
        counts[category] += 1

    for category in downloads:
        print(category)
        print("Downloads:", downloads[category])
        print("Average rating:", round(ratings[category] / counts[category], 2))

    return downloads