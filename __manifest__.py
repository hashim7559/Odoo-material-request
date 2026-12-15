# -*- coding: utf-8 -*-
{
    'name': 'Material Request',
    'depends': ['base', 'hr','stock','purchase'],
    'data': [
        'security/ir.access.csv',
        'views/material_request_views.xml',
        'views/res_config_settings_views.xml',
        'views/material_request_menus.xml',
        'data/mail_activity_type_data.xml',

    ]
}
