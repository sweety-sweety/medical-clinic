class InvalidPatientError(Exception):
    """Выбрасывается, если данные пациента некорректны"""
    def __init__(self, message="Данные пациента недействительны"):
        super().__init__(message)


class PermissionDeniedError(Exception):
    """Выбрасывается, если у пользователя нет прав доступа"""
    def __init__(self, message="У пользователя нет прав доступа"):
        super().__init__(message)


class AppointmentNotFoundError(Exception):
    """Выбрасывается, если прием не найден"""
    def __init__(self, message="Прием не найден"):
        super().__init__(message)


class ServiceError(Exception):
    """Выбрасывается при ошибках с услугами (например, при добавлении некорректной услуги)"""
    def __init__(self, message="Ошибка с услугой"):
        super().__init__(message)
