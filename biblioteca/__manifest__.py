{
    'name': 'Biblioteca',
    'version': '1.0',
    'summary': 'Gestão de livros da biblioteca',
    'description': 'Módulo simples para gerir livros em uma biblioteca.',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/book_views.xml',
    ],
    'installable': True,
    'application': True,
}
