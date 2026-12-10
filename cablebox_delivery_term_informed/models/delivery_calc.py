"""Cálculo del plazo de entrega Palazzoli (réplica de la hoja Excel de tarifa).

Reglas (iguales al Excel):
- Plazo del producto: '4' = 4, '9' = 9, 'D' = 25 días laborables.
- Días laborables = lunes a viernes (sin festivos, como WORKDAY.INTL del Excel).
- Palazzoli expide desde Italia el primer y el tercer lunes de cada mes.
  Primer lunes = primer lunes a partir del día 1; tercer lunes = primer lunes
  a partir del día 15.
- Se elige la primera salida cuya fecha límite de pedido
  (salida - plazo laborable) sea >= fecha de partida.
- Entrega aproximada = salida + 9 días naturales de tránsito.
"""
from datetime import date, timedelta

LEAD_DAYS = {"4": 4, "9": 9, "D": 25}
TRANSIT_DAYS = 9


def add_workdays(start, days):
    """Suma (days>0) o resta (days<0) días laborables (lunes-viernes)."""
    step = 1 if days >= 0 else -1
    current = start
    remaining = abs(days)
    while remaining:
        current += timedelta(days=step)
        if current.weekday() < 5:
            remaining -= 1
    return current


def _first_monday_on_or_after(day):
    return day + timedelta(days=(7 - day.weekday()) % 7)


def shipping_dates(start, months=24):
    """Salidas de Italia (1.er y 3.er lunes de mes) desde el mes de `start`."""
    result = []
    year, month = start.year, start.month
    for _i in range(months):
        first = date(year, month, 1)
        result.append(_first_monday_on_or_after(first))
        result.append(_first_monday_on_or_after(first + timedelta(days=14)))
        month += 1
        if month > 12:
            month, year = 1, year + 1
    return sorted(result)


def compute_dates(start, lead_code):
    """Devuelve (salida, fecha_limite_pedido, entrega_aprox) o None."""
    lead = LEAD_DAYS.get(lead_code)
    if not lead:
        return None
    for ship in shipping_dates(start):
        deadline = add_workdays(ship, -lead)
        if deadline >= start:
            return ship, deadline, ship + timedelta(days=TRANSIT_DAYS)
    return None
