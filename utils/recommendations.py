
RECOMMENDATIONS = {
    "cardboard": {
        "recyclable": "Yes",
        "disposal": "Place in a paper and cardboard recycling bin.",
        "preparation": "Keep cardboard clean, dry and flattened.",
        "environment": "Recycling cardboard saves trees and reduces landfill waste."
    },

    "glass": {
        "recyclable": "Yes",
        "disposal": "Place in a designated glass recycling container.",
        "preparation": "Empty and rinse containers. Handle broken glass safely.",
        "environment": "Glass can be recycled repeatedly without losing quality."
    },

    "metal": {
        "recyclable": "Yes",
        "disposal": "Place accepted metal items in a metal recycling bin.",
        "preparation": "Empty and clean cans and containers.",
        "environment": "Metal recycling saves energy and reduces mining."
    },

    "paper": {
        "recyclable": "Yes",
        "disposal": "Place clean paper in a paper recycling bin.",
        "preparation": "Keep paper dry and free from food contamination.",
        "environment": "Paper recycling reduces tree consumption and landfill waste."
    },

    "plastic": {
        "recyclable": "Depends on the plastic type and local facilities",
        "disposal": "Check the recycling symbol and local collection rules.",
        "preparation": "Empty, rinse and dry containers before disposal.",
        "environment": "Proper plastic recycling helps reduce pollution and conserve resources."
    },

    "trash": {
        "recyclable": "Usually not recyclable through standard recycling streams",
        "disposal": "Use the appropriate residual-waste collection system.",
        "preparation": "Separate any recyclable materials before disposal.",
        "environment": "Correct waste segregation helps reduce landfill pollution."
    }
}


def get_recommendation(category):
    return RECOMMENDATIONS.get(
        category.lower(),
        None
    )
