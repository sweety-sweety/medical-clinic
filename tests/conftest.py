# этот conftest добавляет корень проекта в sys.path перед запуском тестов
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # папка medical_clinic
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
