BUSINESSES = {
    "restaurant": {
        "id": "restaurant",
        "business_name": "Ruzhytsky's Bakery",
        "category": "Restaurant / Bakery",
        "description": "A business that combines in-house production with retail sale of fresh bread, pastries, and confectionery.",
        "overall_rating": {
            "profitability_level": "medium",
            "payback_period": "18-24 months",
            "difficulty_of_start": "medium"
        },
        "key_indicators": {
            "startup_capital": 25000,
            "employees": 5,
            "monthly_expenses": 8000,
            "monthly_income": 12000
        },
        "additional": {
            "what_you_need": ["Commercial kitchen equipment", "Food license", "Location lease", "Supplier contracts"],
            "main_risks": ["High competition", "Food waste", "Seasonal demand fluctuations"]
        }
    },
    "car_rental": {
        "id": "car_rental",
        "business_name": "Tachki",
        "category": "Car Rental",
        "description": "A service-based business that provides customers with temporary access to a fleet of vehicles.",
        "overall_rating": {
            "profitability_level": "high",
            "payback_period": "24-36 months",
            "difficulty_of_start": "high"
        },
        "key_indicators": {
            "startup_capital": 80000,
            "employees": 3,
            "monthly_expenses": 15000,
            "monthly_income": 22000
        },
        "additional": {
            "what_you_need": ["Fleet of vehicles", "Insurance", "Rental software", "Parking location"],
            "main_risks": ["Vehicle damage", "High insurance costs", "Market saturation"]
        }
    }
}

def read_all():
    return list(BUSINESSES.values())

def read_one(business_id):
    if business_id in BUSINESSES:
        return BUSINESSES[business_id]
    return None