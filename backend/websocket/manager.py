"""Mengelola koneksi WebSocket dan mengirim pesan ke semua klien."""

from datetime import datetime

from fastapi import WebSocket


class ConnectionManager:
    def __init__(self):
        self.clients = {}  # websocket -> nama pengguna
        self.nomor_terakhir = 0
        self.nomor_tab = {}  # id tab -> nomor, agar refresh tidak ganti nama

    async def connect(self, websocket: WebSocket) -> str:
        await websocket.accept()
        id_tab = websocket.query_params.get("tab") or str(id(websocket))
        if id_tab not in self.nomor_tab:
            self.nomor_terakhir += 1
            self.nomor_tab[id_tab] = self.nomor_terakhir
        nama = f"Pengguna-{self.nomor_tab[id_tab]}"
        self.clients[websocket] = nama
        return nama

    def disconnect(self, websocket: WebSocket):
        self.clients.pop(websocket, None)

    async def broadcast(self, jenis, pesan, **tambahan):
        data = {
            "jenis": jenis,
            "waktu": datetime.now().strftime("%H:%M:%S"),
            "pesan": pesan,
            "online": len(self.clients),
            **tambahan,
        }
        for klien in list(self.clients):
            try:
                await klien.send_json(data)
            except Exception:
                self.disconnect(klien)


manager = ConnectionManager()
