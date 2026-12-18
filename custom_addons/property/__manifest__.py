{
    'name': 'Addons One',
    'author': 'Mohamed Gomaa Ali',
    'category': '',
    'version': '18.0.0.1.0',
    'depends': [
        'base',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/base_menues.xml',
        'views/property_view.xml',
        'views/owner_view.xml',
        'views/tag_view.xml'
    ],
    'assets': {
        'web.assets_backend': [
            'property/static/src/css/property.css',
        ]
    },

    'application': True,
}
