"""Общая модель инвентаризации."""

from dataclasses import dataclass
from datetime import date

CATEGORIES = ("Компьютеры", "Мониторы")


@dataclass(frozen=True)
class Equipment:
    """Карточка устройства со сроком следующего обслуживания."""

    serial: str
    name: str
    category: str
    responsible: str
    room: str
    service_due: str

    def __post_init__(self):
        """Проверить поля карточки."""
        for value in (self.serial, self.name, self.responsible, self.room):
            if not isinstance(value, str) or not value.strip():
                raise ValueError("Серийный номер, название, ответственный и аудитория обязательны.")
        if self.category not in CATEGORIES:
            raise ValueError(f"Допустимые категории: {', '.join(CATEGORIES)}.")
        if not isinstance(self.service_due, str):
            raise ValueError("Дата обслуживания должна быть строкой ГГГГ-ММ-ДД.")
        if date.fromisoformat(self.service_due).isoformat() != self.service_due:
            raise ValueError("Укажи дату в формате ГГГГ-ММ-ДД.")
