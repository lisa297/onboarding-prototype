from ai_extract import build_business_catalog
from data_mapper import map_json_to_standard
from onboarding import generate_onboarding_script

if __name__ == "__main__":
    business_name = "אבי מיזוג חיפה"

    # 1️⃣ שליפה של JSON גולמי מהאתרים
    raw_catalog = build_business_catalog(business_name)

    # 2️⃣ המרה למבנה אחיד
    clean_data = map_json_to_standard(raw_catalog)

    # 3️⃣ יצירת תסריט Onboarding
    onboarding_script = generate_onboarding_script(clean_data)

    print(onboarding_script)