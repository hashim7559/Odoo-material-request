# -*- coding: utf-8 -*-
from odoo import fields, models

class PurchaseOrder(models.Model):
    '''this class represent purchase order in the material request module.'''
    _inherit = "purchase.order"

    material_id = fields.Many2one('material.request')
