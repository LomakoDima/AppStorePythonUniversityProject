from sorting import selection_sort


class App:
    def __init__(self, app_id, name, category, rating, downloads, price):
        self._id = app_id
        self._name = name
        self._category = category
        self._rating = rating
        self._downloads = downloads
        self._price = price
        self._version = "1.0"
        self._rating_count = 1

    def __str__(self):
        return self._name + " - " + str(self._rating)

    def update_version(self, new_version):
        if new_version != "":
            self._version = new_version
        else:
            print("Invalid version")

    def add_rating(self, stars):
        if 0 <= stars <= 5:
            total = self._rating * self._rating_count
            self._rating_count += 1
            self._rating = (total + stars) / self._rating_count
        else:
            print("Invalid rating")

    def revenue(self):
        return self._downloads * self._price

class PaidApp(App):
    def __init__(self, app_id, name, category, rating, downloads, price):
        App.__init__(self, app_id, name, category, rating, downloads, price)
        self._in_app_purchases = 0

    def revenue(self):
        return self._downloads * self._price + self._in_app_purchases

class AppStore:
    def __init__(self):
        self.apps = {}

    def add(self, app):
        self.apps[app._id] = app

    def remove(self, app_id):
        if app_id in self.apps:
            del self.apps[app_id]

    def find(self, app_id):
        if app_id in self.apps:
            return self.apps[app_id]

        return None

    def free_apps(self):
        result = []

        for app in self.apps.values():
            if app._price == 0:
                result.append(app)

        return result

    def records(self):
        result = []

        for app in self.apps.values():
            result.append((
                app._id, app._name, app._category,
                app._rating, app._downloads, app._price
            ))

        return result

    def top_charts(self, category, n):
        result = []

        for app in self.records():
            if category is None or app[2] == category:
                result.append(app)

        selection_sort(result)

        return result[:n]

def create_store(apps):
    store = AppStore()

    for app in apps:
        if app[5] > 0:
            obj = PaidApp(app[0], app[1], app[2],
                          app[3], app[4], app[5])
        else:
            obj = App(app[0], app[1], app[2],
                      app[3], app[4], app[5])

        store.add(obj)

    return store