"""Миксины: логирование и уведомления."""

from datetime import datetime
from clinic.utils import logger


class LoggingMixin:
    """Миксин, предоставляющий метод log_action для логирования."""

    def log_action(self, action: str):
        """
        Логирует действие в централизованный логер.
        :param action: текст действия
        """
        logger.info(action)


class NotificationMixin:
    """Миксин, предоставляющий метод send_notification для уведомлений."""

    def send_notification(self, message: str):
        """
        Отправляет уведомление — в этой демо-версии выводит в консоль и логирует.
        :param message: текст уведомления
        """
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[Уведомление] {ts} — {message}")
        logger.info(f"Notification: {message}")
