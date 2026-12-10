from odoo import fields, models


class ProductTemplate(models.Model):
    _inherit = "product.template"

    palazzoli_lead_code = fields.Selection(
        [("4", "4 días laborables"), ("9", "9 días laborables"), ("D", "25 días laborables (consultar)")],
        string="Plazo de entrega (tarifa)",
        help="Plazo de entrega desde pedido según la tarifa del proveedor.",
    )
    palazzoli_state = fields.Selection(
        [
            ("1", "Nuevo"),
            ("2", "Agotado, en vías de cancelación"),
            ("3", "Gestionado en almacén"),
            ("6", "Por encargo"),
            ("7", "A contrato, en vías de agotamiento"),
        ],
        string="Estado producto (tarifa)",
    )
