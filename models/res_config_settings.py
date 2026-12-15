# -*- coding: utf-8 -*-

from odoo import fields, models

class ResConfigSettings(models.TransientModel):
    '''
    this class in used to add Requisition Head into res.config.settings.
    '''
    _inherit = "res.config.settings"

    requisition = fields.Boolean(string="Requisition Head",
                                 related="company_id.requisition",
                                 readonly=False)
    requisition_head_id = fields.Many2one("res.users",
                                          "Requisition Head",
                                          domain='[("share", "=", False)]',
                                        related="company_id.requisition_head_id",
                                          readonly=False)
