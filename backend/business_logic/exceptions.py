"""Custom exception untuk aturan bisnis."""


class DomainError(Exception):
    """Induk semua error bisnis."""


class InvalidNameError(DomainError):
    pass


class InvalidStockError(DomainError):
    pass


class InvalidValueError(DomainError):
    pass


class NotFoundError(DomainError):
    pass
