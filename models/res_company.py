# -*- coding: utf-8 -*-
from odoo import fields, models
class ResCompany(models.Model):
    '''this class is used to inherit and add two filed in res.comapny'''
    _inherit = "res.company"


    requisition_head_id = fields.Many2one('res.users',
                            default=lambda self: self.env.user.employee_id)

    requisition = fields.Boolean(string="Requisition head")