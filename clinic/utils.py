import logging

# Настройка логирования для всей системы клиники
logger = logging.getLogger("ClinicLogger")
logger.setLevel(logging.INFO)

# Форматирование логов
formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")

# Логирование в файл
file_handler = logging.FileHandler("clinic.log", encoding="utf-8")
file_handler.setFormatter(formatter)

# Логирование в консоль
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)

# Добавляем обработчики
logger.addHandler(file_handler)
logger.addHandler(console_handler)
