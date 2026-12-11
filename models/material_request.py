# -*- coding: utf-8 -*-
from odoo import api, fields, models,Command
class MaterialRequest(models.Model):

    _name = 'material.request'
    _description = 'Material Request'

    employee_id = fields.Many2one('hr.employee','Employee',
                                  )
    state = fields.Selection([('new','New'),
                              ('to_approve','To Approve'),
                              ('approved','Approved'),
                              ('confirmed','Confirmed'),],
                             default='new')
    user_id = fields.Many2one('res.users','Manager')
    company_id = fields.Many2one('res.company','Company',
                                 default=lambda self: self.env.company)


    material_line_ids = fields.One2many('material.line',
                                        'request_id')

    def request_to_approve(self):
        self.state = 'to_approve'
        manager = self.env['managers.request']
        manager.create({
            'employee_id':self.employee_id.id,
            'user_id': self.user_id.id,
            'company_id': self.company_id.id,
            'ref':f'The request created by : {self.employee_id.name}'
        })
        print('hello')

    def _compute_display_name(self):
        self.display_name = 'New'
        if self.id:
            self.display_name = self.id