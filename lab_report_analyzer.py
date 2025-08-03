import pytesseract
import cv2

def analyze_lab_report(image_path):
    try:
        img = cv2.imread(image_path)
        text = pytesseract.image_to_string(img)

        results = []
        if "Hb" in text or "Hemoglobin" in text:
            results.append("Hemoglobin check: Low Hb may indicate anemia.")
        if "Sugar" in text or "Glucose" in text:
            results.append("Sugar check: High sugar may indicate diabetes.")
        if "Cholesterol" in text:
            results.append("Cholesterol check: High cholesterol may cause heart issues.")

        if not results:
            results.append("Could not analyze report. Please consult doctor.")

        return text, results
    except Exception as e:
        return "", [f"Error: {str(e)}"]
