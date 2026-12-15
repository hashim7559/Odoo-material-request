# -*- coding: utf-8 -*-
from odoo import fields, models, api

class MailActivity(models.Model):
    '''
    this class is used to create new material_request_id into mail_activity.
    '''
    _inherit = 'mail.activity'

    material_request_id = fields.Many2one('material.request')
