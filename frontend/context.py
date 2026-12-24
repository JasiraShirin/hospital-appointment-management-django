"""Hospital details shown across the public site. Edit them here, once."""


def site(request):
    return {
        'site': {
            'name': 'Mediplus Hospital',
            'tagline': 'Multi-Speciality Hospital, Kochi, Kerala',
            'phone': '+91 98765 43210',
            'phone_href': '+919876543210',
            'email': 'care@mediplus.example',
            'address_line1': 'Mediplus Hospital, MG Road',
            'address_line2': 'Ernakulam, Kochi, Kerala 682016',
        }
    }
