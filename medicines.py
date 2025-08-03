medicines = {
    "fever": ["Paracetamol 500mg (consult doctor if persists)"],
    "cough": ["Cough syrup like Benadryl (consult pharmacist)"],
    "acidity": ["OTC antacid like Gelusil (consult doctor if frequent)"]
}

def get_medicine(problem):
    return medicines.get(problem.lower(), ["No OTC medicine found"])
