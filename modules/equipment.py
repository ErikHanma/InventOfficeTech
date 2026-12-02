"""Чтение JSON и регистрация оборудования."""

import json
from dataclasses import asdict
from pathlib import Path
from tempfile import NamedTemporaryFile

from core.models import Equipment


def load(path: Path) -> list[Equipment]:
    """Прочитать реестр или вернуть пустой список для нового файла."""
    try:
        records = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []
    if not isinstance(records, list) or not all(isinstance(item, dict) for item in records):
        raise ValueError("Реестр должен содержать JSON-массив карточек.")
    return [Equipment(**record) for record in records]


def add(path: Path, item: Equipment) -> None:
    """Сохранить устройство с уникальным серийным номером."""
    records = load(path)
    if any(record.serial.casefold() == item.serial.casefold() for record in records):
        raise ValueError(f"Серийный номер {item.serial} уже есть в реестре.")
    records.append(item)
    payload = json.dumps([asdict(record) for record in records], ensure_ascii=False, indent=2)
    temp_path = None
    try:
        with NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as file:
            temp_path = Path(file.name)
            file.write(payload + "\n")
        temp_path.replace(path)
    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)
