from models import App, PaidApp, AppStore

class InvalidAppError(Exception):
    pass

def load_apps(filename="apps.txt", logname="errors.log"):
    store = AppStore()

    try:
        with open(filename, "r") as file:
            with open(logname, "w") as errors:
                for line in file:
                    try:
                        data = line.strip().split(";")

                        if len(data) != 6:
                            raise ValueError("Wrong number of fields")

                        app_id = int(data[0])
                        name = data[1]
                        category = data[2]
                        rating = float(data[3])
                        downloads = int(data[4])
                        price = float(data[5])

                        if not 0 <= rating <= 5 or downloads < 0:
                            raise InvalidAppError("Invalid app data")

                        if price > 0:
                            app = PaidApp(app_id, name, category,
                                          rating, downloads, price)
                        else:
                            app = App(app_id, name, category,
                                      rating, downloads, price)

                        store.add(app)

                    except (ValueError, InvalidAppError):
                        errors.write(line)

    except FileNotFoundError:
        print("File not found")
        return None

    except PermissionError:
        print("Permission denied")
        return None

    else:
        print("Apps loaded successfully")
        return store

    finally:
        print("Loading finished")

def save_apps(apps, filename):
    try:
        with open(filename, "w") as file:
            for app in apps:
                line = str(app[0]) + ";" + app[1] + ";"
                line += app[2] + ";" + str(app[3]) + ";"
                line += str(app[4]) + ";" + str(app[5])

                file.write(line + "\n")

        print("File saved:", filename)

    except PermissionError:
        print("Permission denied")

def save_top_charts(store):
    top = store.top_charts(None, 10)
    save_apps(top, "top_charts.txt")

