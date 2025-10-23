"""Утилиты: централизованное логирование и менеджер ID для проекта."""
import logging
from typing import Dict, Any

logger = logging.getLogger("medical_clinic")
logger.setLevel(logging.INFO)

# Форматирование логов
formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")

# Файловый обработчик
file_handler = logging.FileHandler("clinic.log", encoding="utf-8")
file_handler.setFormatter(formatter)

# Консольный обработчик
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)

# Добавляем обработчики (защита от дублирования)
if not logger.handlers:
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)


class IDManager:
    """
    Менеджер ID для пациентов и приёмов.
    Позволяет сохранять/восстанавливать текущее состояние id.
    """
    def __init__(self, next_patient_id: int = 1, next_appointment_id: int = 1):
        self.next_patient_id = next_patient_id
        self.next_appointment_id = next_appointment_id

    def get_next_patient_id(self) -> int:
        val = self.next_patient_id
        self.next_patient_id += 1
        return val

    def get_next_appointment_id(self) -> int:
        val = self.next_appointment_id
        self.next_appointment_id += 1
        return val

    def to_dict(self) -> Dict[str, int]:
        return {
            "next_patient_id": self.next_patient_id,
            "next_appointment_id": self.next_appointment_id,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "IDManager":
        return cls(
            next_patient_id=int(data.get("next_patient_id", 1)),
            next_appointment_id=int(data.get("next_appointment_id", 1)),
        )
