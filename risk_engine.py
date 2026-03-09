from rapidfuzz import process, fuzz
from med_db import MED_DB

medicine_names = list(MED_DB.keys())


def find_medicine(name):

    if not name:
        return None

    cleaned = name.lower().strip()

    match, score, _ = process.extractOne(
        cleaned,
        medicine_names,
        scorer=fuzz.WRatio
    )

    if score >= 70:   # lowered threshold for typos
        return match

    return None


def check_interactions(medicines):

    warnings = []

    for i in range(len(medicines)):
        for j in range(i + 1, len(medicines)):

            m1 = medicines[i]
            m2 = medicines[j]

            if m2 in MED_DB[m1]["interactions"]:
                warnings.append(f"{m1} interacts with {m2}")

    return warnings


def calculate_risk(age, medicines):

    risk = 0

    if age >= 60:
        risk += 20

    if len(medicines) >= 3:
        risk += 30

    interactions = check_interactions(medicines)

    if interactions:
        risk += 40

    return min(risk, 100), interactions