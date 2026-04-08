from openai import OpenAI
import json

OPENAI_API_KEY = "YOUR_OPENAI_API_KEY"
client = OpenAI(api_key=OPENAI_API_KEY)

def generate_onboarding_script(business_data: dict) -> str:
    """יוצר תסריט Onboarding מוכן לשיחה"""
    prompt = f"""אתה מומחה מכירות ושיחות Onboarding לעסקים מקומיים בישראל.  
📥 נתונים על העסק: {json.dumps(business_data, ensure_ascii=False, indent=2)}  

🎯 צור תסריט שיחה:
- פתיחה שמראה מחקר על העסק
- אימות פרטים בצורה טבעית
- שימוש בביקורות ליצירת אמון
- הצגת אתר דמו (אם קיים)
- הסבר ערך האתר (אמינות + יותר פניות)
- סגירה לפגישה / הדגמה

🧠 הנחיות:
- עברית
- שיחה טבעית ולא רובוטית
- אורך עד 2 דקות
- אל תציג JSON"""

    response = client.chat.completions.create(
        model="gpt-5.3",
        messages=[
            {"role": "system", "content": "אתה איש מכירות מומחה לשיחות onboarding"},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    return response.choices[0].message.content