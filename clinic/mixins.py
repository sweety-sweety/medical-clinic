import logging
from datetime import datetime

# Настройка базового логирования
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("clinic.log"),
        logging.StreamHandler()
    ]
)


class LoggingMixin:
    """
    Миксин для логирования действий с пациентами и приемами.
    """

    def log_action(self, action: str):
        """
        Логирует действие.

        :param action: Строка с описанием действия
        """
        logging.info(action)


class NotificationMixin:
    """
    Миксин для отправки уведомлений пациентам.
    """

    def send_notification(self, message: str):
        """
        Отправляет уведомление (например, вывод в консоль).

        :param message: Текст уведомления
        """
        # В реальной системе здесь могла бы быть интеграция с SMS/email
        print(f"[Уведомление] {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - {message}")
        logging.info(f"Notification sent: {message}")
