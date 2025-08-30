from odoo import models, fields

class LibraryBook(models.Model):
    _name = "library.book"
    _description = "Biblioteca"

    name = fields.Char(string="Titulo", required=True)
    author = fields.Char(string="Actor")
    release_date = fields.Date(string="Data de Lancamento")
    pages = fields.Integer(string="numero de paginas")
    available = fields.Boolean(string="Disponivel", default=True)
    price = fields.Float(string="preco")
    image = fields.Binary("Cover")
