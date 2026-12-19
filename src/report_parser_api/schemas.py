from pydantic import BaseModel, Field
from datetime import date


class Time (BaseModel):
    date: date | None = Field(
        default=None,
        description="Datum einer activity als date object."
    )
    work_hours: float | None = Field(
    default=None,
    ge=0,
    description="Arbeitszeit in Stunden als Dezimalzahl, also 3.5 für 3 Stunden und 30 Minuten. Bei fehlender Angabe freilassen."
)

location: str

activity: str

class Item (BaseModel):
    item: str = Field(
        min_length=1,
        max_length=150,
        description="Bezeichnung des verbrauchten Materials oder der Ware in der Grundform (Singular), ohne Mengenangaben oder Einheiten (z. B. 'Zement', 'Kupferrohr', 'Schraube').",
        examples=["Zement", "OSB-Platte", "Backstein"]
    )
    amount: float | None = Field(
        default=None,
        gt=0,
        description="Menge des im Feld 'item' genannten Materials als Dezimalzahl, Brüche wie 3/4 und Formulierungen wie 'ein halber' beispielsweise als 0.75 und 0.5. Bei fehlender Angabe freilassen."
    )
    unit: str | None = Field(
        default=None,
        min_length=1,
        max_length=30,
        description="Maßeinheit für das im Feld 'item' genannte Material, keine Zahlenwerte und möglichst im Singular(z.B. 'Sack' statt 'Säcke'). Leerlassen (null) falls keine Einheit genannt wird.",
        examples=["Meter", "kg", "Stück", "Sack", "Zentner", "Liter"]
    )