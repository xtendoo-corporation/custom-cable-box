from odoo import _, fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    delivery_term_informed = fields.Boolean(
        string="Plazo de entrega informado",
        copy=False,
        tracking=True,
    )
    delivery_ship_date = fields.Date(string="Última salida prevista", copy=False)
    delivery_order_deadline = fields.Date(string="Fecha máx. para formalizar", copy=False)
    delivery_estimated_date = fields.Date(string="Entrega aproximada completa", copy=False)
    delivery_to_consult = fields.Boolean(
        string="Plazo a consultar",
        copy=False,
        help="Alguna línea tiene plazo de 25 días laborables (a consultar con la empresa).",
    )
    delivery_withdrawal_warning = fields.Char(string="Aviso de stock", copy=False)

    def _compute_delivery_term(self, start=None):
        """Calcula y guarda el plazo de entrega de pedido y líneas."""
        start = start or fields.Date.context_today(self)
        for order in self:
            lines = order.order_line.filtered(lambda l: not l.display_type and l.product_id)
            lines._compute_delivery_term(start)
            calc = lines.filtered("delivery_ship_date")
            withdrawn = lines.filtered(
                lambda l: l.product_id.product_tmpl_id.palazzoli_state in ("2", "7")
            )
            order.write({
                "delivery_ship_date": max(calc.mapped("delivery_ship_date"), default=False),
                "delivery_order_deadline": min(calc.mapped("delivery_order_deadline"), default=False),
                "delivery_estimated_date": max(calc.mapped("delivery_estimated_date"), default=False),
                "delivery_to_consult": any(calc.mapped("delivery_to_consult")),
                "delivery_withdrawal_warning": withdrawn and _(
                    "Producto(s) en vías de retirada: %s",
                    ", ".join(withdrawn.mapped("product_id.default_code")),
                ) or False,
            })

    def action_confirm(self):
        res = super().action_confirm()
        # La fecha de partida es la de confirmación del pedido
        self._compute_delivery_term(fields.Date.context_today(self))
        return res

    def action_recompute_delivery_term(self):
        self._compute_delivery_term(fields.Date.context_today(self))
