exercises = {
    "back pain": ["Yoga: Bhujangasana", "Stretching", "Light walking"],
    "stress": ["Meditation", "Breathing exercises", "Walking"],
    "obesity": ["Jogging", "Cycling", "Yoga"]
}

def get_exercise(problem):
    return exercises.get(problem.lower(), ["No exercise found"])
