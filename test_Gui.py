import tkinter as tk

import Gui


class DummyResponse:
    def __init__(self, json_data, status_code=200):
        self._json = json_data
        self.status_code = status_code

    def json(self):
        return self._json

    def raise_for_status(self):
        if not (200 <= self.status_code < 300):
            raise Exception("HTTP error")


def test_refresh_list_updates_listbox(monkeypatch):
    # monkeypatch requests.get used in load_all
    def fake_get(url, params=None):
        items = [
            {"id": "1", "name": "Book A", "author": "A", "publication_date": "2020", "category": "Book"},
            {"id": "2", "name": "Film B", "author": "B", "publication_date": "2021", "category": "Film"},
        ]
        return DummyResponse(items)

    monkeypatch.setattr(Gui, "requests", type("R", (), {"get": staticmethod(fake_get)}))

    root = tk.Tk()
    root.withdraw()  # do not show window
    app = Gui.LibraryApp(root, autoload=False)
    app.load_all()

    # after load_all, listbox should have 2 items
    assert app.listbox.size() == 2
    assert "Book A" in app.listbox.get(0)
    assert "Film B" in app.listbox.get(1)

    root.destroy()