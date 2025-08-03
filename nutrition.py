nutrition = {
    "diabetes": ["Avoid sugar", "Eat high-fiber food", "Drink water"],
    "hypertension": ["Reduce salt", "Eat bananas & spinach", "Exercise"],
    "obesity": ["High protein diet", "Avoid fried food", "Green tea"]
}

def get_nutrition(problem):
    return nutrition.get(problem.lower(), ["No specific diet found"])
