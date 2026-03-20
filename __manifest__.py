# -*- coding: utf-8 -*-
{
    'name': "pos_openapi_addon",

    'summary': "Point of Sale addon for documento commerciale",

    'description': """
Odoo Point of Sale addon for issuing the Italian "Documento Commerciale" via the OpenAPI Invoice API.
    """,

    'author': "Roberto Piva, Rullo Lab srls",
    'website': "https://www.rullolab.it",

    'category': 'Point of Sale',
    'version': '0.1',

    'depends': ['base'],

    # always loaded
    'data': [
        # 'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
    ],

    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

