remedies = {
    "fever": ["Drink warm water", "Tulsi tea", "Rest well"],
    "cough": ["Ginger + honey", "Steam inhalation"],
    "acidity": ["Jeera water", "Banana", "Buttermilk"],
}

def get_remedy(problem):
    return remedies.get(problem.lower(), ["No remedy found"])
