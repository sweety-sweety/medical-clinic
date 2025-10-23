"""Утилиты: централизованное логирование для проекта."""

import logging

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

# Добавляем обработчики, если они ещё не добавлены (чтобы не дублировать при повторном импорте)
if not logger.handlers:
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
