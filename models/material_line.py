from odoo import api, fields, models
class MaterialLine(models.Model):
    _name = "material.line"
    _description = "Material Line"

    product_id = fields.Many2one('product.template', string="Product")
    method = fields.Selection([('purchase_order','Purchase Order'),
                               ('internal_transfer','Internal Transfer'),])
    quantity = fields.Float(string="Quantity",default=1)
    request_id = fields.Many2one('material.request', string="Request")
