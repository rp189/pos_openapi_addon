# -*- coding: utf-8 -*-
# from odoo import http


# class PosOpenapiAddon(http.Controller):
#     @http.route('/pos_openapi_addon/pos_openapi_addon', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/pos_openapi_addon/pos_openapi_addon/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('pos_openapi_addon.listing', {
#             'root': '/pos_openapi_addon/pos_openapi_addon',
#             'objects': http.request.env['pos_openapi_addon.pos_openapi_addon'].search([]),
#         })

#     @http.route('/pos_openapi_addon/pos_openapi_addon/objects/<model("pos_openapi_addon.pos_openapi_addon"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('pos_openapi_addon.object', {
#             'object': obj
#         })

