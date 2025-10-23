"""Пользовательские исключения для системы клиники."""

class InvalidPatientError(Exception):
    """Выбрасывается, если данные пациента некорректны."""
    def __init__(self, message: str = "Данные пациента недействительны"):
        super().__init__(message)


class PermissionDeniedError(Exception):
    """Выбрасывается, если у пользователя нет прав доступа."""
    def __init__(self, message: str = "У пользователя нет прав доступа"):
        super().__init__(message)


class AppointmentNotFoundError(Exception):
    """Выбрасывается, если прием не найден."""
    def __init__(self, message: str = "Прием не найден"):
        super().__init__(message)


class ServiceError(Exception):
    """Выбрасывается при ошибках с услугами."""
    def __init__(self, message: str = "Ошибка с услугой"):
        super().__init__(message)
