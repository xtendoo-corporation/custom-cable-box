from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    delivery_term_informed = fields.Boolean(
        string="Plazo de entrega informado",
        copy=False,
        tracking=True,
    )
