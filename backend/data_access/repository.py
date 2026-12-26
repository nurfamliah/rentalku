"""Data Access Layer: hanya mengurus penyimpanan data (di memori)."""


class MemoryRepository:
    def __init__(self):
        self._data = {}
        self._id_terakhir = 0

    def add(self, item: dict) -> dict:
        self._id_terakhir += 1
        item["id"] = self._id_terakhir
        self._data[item["id"]] = item
        return item

    def get(self, item_id: int):
        return self._data.get(item_id)

    def get_all(self) -> list:
        return list(self._data.values())

    def delete(self, item_id: int):
        self._data.pop(item_id, None)
