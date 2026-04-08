from ai_extract import build_business_catalog
from data_mapper import map_json_to_standard
from onboarding import generate_onboarding_script

if __name__ == "__main__":
    business_name = "אבי מיזוג חיפה"

    # 1️⃣ Fetch raw JSON from websites
    raw_catalog = build_business_catalog(business_name)

    # 2️⃣ Convert to a standardized structure
    clean_data = map_json_to_standard(raw_catalog)

    # 3️⃣ Generate the Onboarding script
    onboarding_script = generate_onboarding_script(clean_data)

    print(onboarding_script)