# -*- coding: utf-8 -*-
from odoo import api, fields, models
class MaterialLine(models.Model):
    '''
    material line  used to add lines in the material request
    fields:
    product_id:- many2one field  product.product
    method :- selection
    quantity :- float product quantity
    request_id :- many2one field  material.request
    picking_type_id :- operation type
    source_id :- operation type source location
    destination_id :- operation type destination location
    '''
    _name = "material.line"
    _description = "Material Line"


    product_id = fields.Many2one('product.product', string="Product")
    method = fields.Selection([('purchase_order','Purchase Order'),
                               ('internal_transfer','Internal Transfer')],
                              )
    quantity = fields.Float(string="Quantity",default=1)
    availability = fields.Selection(compute='_compute_availability', string='',
                                    selection=[('available','Available'),
                                               ('unavailable','Unavailable')],)

    request_id = fields.Many2one('material.request', string="Request")

    picking_type_id = fields.Many2one('stock.picking.type',
                                      string="Operation Type",
                                      domain=[('code', '=', 'internal')])
    source_id = fields.Many2one('stock.location', string="Source",
                                domain=[("usage", "=", "internal")])
    destination_id = fields.Many2one('stock.location',
                                     string="Destination",
                                     domain=[("usage", "=", "internal")])

    @api.depends('product_id')
    def _compute_availability(self):
        for record in self:
            if record.product_id.store_by != 'untracked':
                stock = self.env['stock.quant'].search([
                    ('product_id', '=', record.product_id.id),
                    ('location_id', '=', record.source_id.id)])
                print(record.product_id.name, stock.inventory_quantity_auto_apply)
                if stock and stock.inventory_quantity_auto_apply > 0:
                    record.availability = 'available'
                else:
                    record.availability = 'unavailable'
            else:
                record.availability = 'unavailable'

    @api.onchange('picking_type_id')
    def onchange_picking_type(self):
        self.source_id = self.picking_type_id.default_location_src_id.id
        self.destination_id = self.picking_type_id.default_location_dest_id.id
