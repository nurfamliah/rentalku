"""Audit log: mencatat aktivitas request ke aplikasi."""

from abc import ABC, abstractmethod
from collections import Counter, defaultdict, namedtuple

# Immutable: isi log tidak bisa diubah setelah dibuat
LogEntry = namedtuple("LogEntry", ["ip_address", "endpoint", "status_code"])


class ILogTracker(ABC):
    @abstractmethod
    def record_log(self, entry: LogEntry):
        pass

    @abstractmethod
    def get_frequency_by_status(self):
        pass


class MemoryLogTracker(ILogTracker):
    def __init__(self):
        self._entries = []
        self._status_counter = Counter()
        self._endpoints_by_status = defaultdict(list)
        self._unique_ips = set()

    def record_log(self, entry: LogEntry):
        self._entries.append(entry)
        self._status_counter[entry.status_code] += 1
        self._endpoints_by_status[entry.status_code].append(entry.endpoint)
        self._unique_ips.add(entry.ip_address)

    def get_frequency_by_status(self):
        return dict(self._status_counter)

    def get_summary(self):
        return {
            "total_request": len(self._entries),
            "jumlah_per_status": self.get_frequency_by_status(),
            "endpoint_per_status": dict(self._endpoints_by_status),
            "jumlah_ip_unik": len(self._unique_ips),
            "riwayat": [e._asdict() for e in self._entries[-20:]],
        }
