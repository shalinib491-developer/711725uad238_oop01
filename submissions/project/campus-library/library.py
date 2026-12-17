class Library:
    def __init__(self, name):
        self.name = name
        self._items = []

    def add(self, item):
        self._items.append(item)

    def find(self, title):
        for item in self._items:
            if item.title == title:
                return item
        return None

    def report(self):
        for item in self._items:
            print(item.describe(), "-", item.loan_days(), "days")

    def __len__(self):
        return len(self._items)

    def __contains__(self, title):
        return any(item.title == title for item in self._items)

    def __iter__(self):
        return iter(self._items)