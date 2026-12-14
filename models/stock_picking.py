# -*- coding: utf-8 -*-
from odoo import models, fields
class StockPicking(models.Model):
    '''this class represent stock picking in the material request module.'''
    _inherit = "stock.picking"

    material_id = fields.Many2one('material.request')
