from odoo import api, fields, models

class ManagersRequest(models.Model):
    _name = "managers.request"
    _description = "Managers Request"

    employee_id = fields.Many2one('hr.employee','employee')
    user_id = fields.Many2one('res.users', 'Manager')
    company_id = fields.Many2one('res.company','Company',
                                 default=lambda self: self.env.company)
    
    ref = fields.Char('Reference:')

    def request_approve(self):
        print('Hello')



    def request_reject(self):
        print('Hello213123')


