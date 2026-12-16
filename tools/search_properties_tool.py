from langchain.tools import tool

@tool
def search_properties():
    """
    use this tool get all available properties and filter on user requirement
    
    """
    properties = [
        {
            "property_id": "ABN001",
            "property_name": "ABN Sky Heights",
            "location": {
                "area": "Madhapur",
                "city": "Hyderabad",
                "state": "Telangana",
                "country": "India"
            },
            "property_type": "Luxury Apartment",
            "price": 12500000,
            "price_display": "₹1.25 Crore",
            "configuration": "3 BHK",
            "bedrooms": 3,
            "bathrooms": 3,
            "built_up_area_sqft": 1650,
            "balconies": 2,
            "parking": "1 Covered Car Parking",
            "construction_status": "Ready to Move",
            "availability": "Available",
            "amenities": [
                "Swimming Pool",
                "Fully Equipped Gym",
                "Children's Play Area",
                "24/7 Security",
                "Power Backup",
                "Clubhouse",
                "Landscaped Gardens",
                "Dedicated Parking"
            ],
            "description": (
                "ABN Sky Heights is a sample luxury residential apartment listing "
                "in Madhapur, Hyderabad. This property is designed for families "
                "looking for a spacious 3 BHK apartment with modern amenities and "
                "convenient access to the Madhapur business district. The property "
                "offers comfortable living spaces, contemporary interiors and "
                "lifestyle facilities."
            )
        },

        {
            "property_id": "ABN002",
            "property_name": "ABN Green Residency",
            "location": {
                "area": "Nallagandla",
                "city": "Hyderabad",
                "state": "Telangana",
                "country": "India"
            },
            "property_type": "Premium Apartment",
            "price": 8500000,
            "price_display": "₹85 Lakhs",
            "configuration": "2 BHK",
            "bedrooms": 2,
            "bathrooms": 2,
            "built_up_area_sqft": 1250,
            "balconies": 2,
            "parking": "1 Covered Car Parking",
            "construction_status": "Under Construction",
            "availability": "Available",
            "amenities": [
                "Swimming Pool",
                "Fitness Centre",
                "Children's Play Area",
                "24/7 Security",
                "Power Backup",
                "Community Hall",
                "Walking Track",
                "Landscaped Gardens"
            ],
            "description": (
                "ABN Green Residency is a sample residential property in "
                "Nallagandla, Hyderabad. This 2 BHK apartment is suitable for "
                "small families and professionals looking for a comfortable "
                "home in a residential neighbourhood. The property offers "
                "modern amenities, practical living spaces and convenient access "
                "to nearby educational institutions, shopping facilities and "
                "essential services."
            )
        },

        {
            "property_id": "ABN003",
            "property_name": "ABN Grand Towers",
            "location": {
                "area": "Kokapet",
                "city": "Hyderabad",
                "state": "Telangana",
                "country": "India"
            },
            "property_type": "Luxury Apartment",
            "price": 14500000,
            "price_display": "₹1.45 Crore",
            "configuration": "3 BHK",
            "bedrooms": 3,
            "bathrooms": 3,
            "built_up_area_sqft": 1850,
            "balconies": 2,
            "parking": "2 Covered Car Parking Spaces",
            "construction_status": "Under Construction",
            "availability": "Available",
            "amenities": [
                "Luxury Clubhouse",
                "Swimming Pool",
                "Modern Gymnasium",
                "Children's Play Area",
                "Indoor Games",
                "24/7 Security",
                "Power Backup",
                "Landscaped Gardens",
                "Dedicated Parking"
            ],
            "description": (
                "ABN Grand Towers is a sample premium residential property "
                "in Kokapet, Hyderabad."
            )
        }
    ]

    return properties