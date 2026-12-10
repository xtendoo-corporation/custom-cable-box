"""Importa plazo y estado de la tarifa Palazzoli a los productos.

Uso (shell de Odoo):
    odoo shell -d <db> < import_catalog.py
Requiere /tmp/cat.json: lista [[codigo, plazo, estado], ...] extraída de la
hoja "Palazzoli Ibérica 141" del Excel (columnas A, D y F).
La referencia se normaliza igual que el Excel (mayúsculas, sin espacios
ni - . / _).
"""
import json
import re

catalog = {}
for code, lead, state in json.load(open("/tmp/cat.json")):
    catalog[re.sub(r"[\s\-./_]", "", code.upper())] = (lead, state)

done = 0
for tmpl in env["product.template"].search([("default_code", "!=", False)]):
    key = re.sub(r"[\s\-./_]", "", tmpl.default_code.upper())
    if key in catalog:
        lead, state = catalog[key]
        tmpl.write({
            "palazzoli_lead_code": lead if lead in ("4", "9", "D") else False,
            "palazzoli_state": state if state in ("1", "2", "3", "6", "7") else False,
        })
        done += 1
env.cr.commit()
print("Productos actualizados:", done)
