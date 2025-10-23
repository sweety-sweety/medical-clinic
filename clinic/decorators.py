"""Декоратор check_permissions для проверки прав доступа."""

from functools import wraps
from clinic.exceptions import PermissionDeniedError


def check_permissions(required_role: str):
    """
    Декоратор для проверки, соответствует ли роль текущего объекта required_role.
    Ожидает, что объект (self) имеет атрибут `role`.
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
