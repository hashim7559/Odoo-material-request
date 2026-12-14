# -*- coding: utf-8 -*-
from odoo import fields, models,Command
from odoo.exceptions import UserError
class MaterialRequest(models.Model):
    '''material request module used to create a new material request and
    manage it, that manages two operations internal transfer and purchase order.'''

    _name = 'material.request'
    _description = 'Material Request'

    employee_id = fields.Many2one('hr.employee','Employee',
                                  default=lambda self: self.env.user.employee_id.id)
    emp_user_id = fields.Many2one('res.users', related='employee_id.user_id')
    state = fields.Selection([('new','New'),
                              ('to_approve','To Approve'),
                              ('approved','Approved'),
                              ('confirmed','Confirmed'),
                              ('rejected','Rejected'),],
                             default='new')
    manager_id = fields.Many2one('hr.employee','Manager',related='employee_id.parent_id')
    manager_user_id = fields.Many2one('res.users', related='manager_id.user_id')
    company_id = fields.Many2one('res.company','Company',
                                 default=lambda self: self.env.company)
    purchase_order = fields.Integer(compute='_compute_purchase_order')
    internal_transfer = fields.Integer(compute='_compute_internal_transfer')


    material_line_ids = fields.One2many('material.line',
                                        'request_id')

    def _compute_purchase_order(self):
        self.purchase_order = (self.env['purchase.order']
                               .search_count([('material_id', '=', self.id)]))

    def _compute_internal_transfer(self):
        self.internal_transfer = (self.env['stock.picking'].
                                  search_count([('material_id', '=', self.id)]))

    def request_to_approve(self):
        '''
        sent request to approver to approve the material request.
        if the product don't have vendor(purchase) -> raise userError
        if the product doesn't have availability(internal) -> raise userError
        param:
            self
        '''
        for line in self.material_line_ids:
            if line.method == 'purchase_order':
                if not line.product_id.seller_ids:
                    raise UserError(f'The {line.product_id.name} product is not have vendor to purchase.')
            else:
                if line.availability == 'unavailable':
                    raise UserError(f'The {line.product_id.name} product is not available in {line.source_id.name}.')
        self.state = 'to_approve'

    def approve(self):
        '''
        Approve button it visible to assigned manager.
        param:
            self
        '''
        self.state = 'approved'

    def reject(self):
        '''
            reject button it visible to assigned manager.
            param:
                self
            '''
        print(self.env.user)
        self.state = 'rejected'

    def next_move(self):
        '''
        next move button it visible to employee it manages the method's if it is
        purchase order creates and if it is internal transfer create
        corresponding sale order.
        param:
            self
        '''
        if self.material_line_ids:
            for line in self.material_line_ids:
                if line.method == 'purchase_order':
                    print('purchase_order created for',line.product_id.name)
                    if line.product_id.seller_ids:
                        self.env['purchase.order'].create({
                            'partner_id': line.product_id.seller_ids[0].partner_id.id,
                            'material_id': self.id,
                            'order_line': [Command.create({
                                'product_id': line.product_id.id,
                                'product_qty': line.quantity,
                                'price_unit': line.product_id.seller_ids[0].price,
                            })]
                        })
                else:
                    print('internal transfer created for',line.product_id.name)
                    self.env['stock.picking'].create({
                        'picking_type_id': line.picking_type_id.id,
                        'location_id':line.source_id.id,
                        'location_dest_id':line.destination_id.id,
                        'material_id': self.id,
                        'move_ids':[Command.create({
                            'product_id': line.product_id.id,
                            'product_uom_qty': line.quantity,
                        })]
                    })
            self.state = 'confirmed'

    def action_purchase_orders(self):
        '''
        action button to redirect to purchase order added the domain also.
        '''
        action = self.env['ir.actions.actions']._for_xml_id('purchase.purchase_rfq')
        action['domain'] = [('material_id', '=', self.id)]
        return action

    def action_internal_transfer(self):
        '''
        action button to redirect to internal transfer added the domain also.
        '''
        action = self.env['ir.actions.actions']._for_xml_id('stock.action_picking_tree_internal')
        action['domain'] = [('material_id', '=', self.id)]
        return action

    def _compute_display_name(self):
        self.display_name = 'New'
        if self.id:
            self.display_name = self.id
