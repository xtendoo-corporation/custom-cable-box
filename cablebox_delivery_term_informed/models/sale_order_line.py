from odoo import fields, models

from .delivery_calc import compute_dates


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    delivery_ship_date = fields.Date(string="Salida prevista", copy=False)
    delivery_order_deadline = fields.Date(string="Fecha máx. pedido", copy=False)
    delivery_estimated_date = fields.Date(string="Entrega aprox.", copy=False)
    delivery_to_consult = fields.Boolean(string="Plazo a consultar", copy=False)

    def _compute_delivery_term(self, start):
        for line in self:
            vals = {
                "delivery_ship_date": False,
                "delivery_order_deadline": False,
                "delivery_estimated_date": False,
                "delivery_to_consult": False,
            }
            code = line.product_id.product_tmpl_id.palazzoli_lead_code
            result = compute_dates(start, code) if code else None
            if result:
                vals.update(
                    delivery_ship_date=result[0],
                    delivery_order_deadline=result[1],
                    delivery_estimated_date=result[2],
                    delivery_to_consult=(code == "D"),
                )
            line.write(vals)
