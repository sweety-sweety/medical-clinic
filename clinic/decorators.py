from functools import wraps


# Пользовательское исключение для отсутствия прав
class PermissionDeniedError(Exception):
    """Выбрасывается, если у пользователя нет прав доступа"""
    pass


def check_permissions(required_role: str):
    """
    Декоратор для проверки прав доступа пользователя перед выполнением действия.

    :param required_role: Роль, необходимая для выполнения функции (например, 'doctor', 'admin')
    """

    def decorator(func):
        @wraps(func)
        def wrapper(self, *args, **kwargs):
            user_role = getattr(self, "role", None)
            if user_role != required_role:
                raise PermissionDeniedError(f"У пользователя роль '{user_role}', требуется '{required_role}'")
            return func(self, *args, **kwargs)

        return wrapper

    return decorator
