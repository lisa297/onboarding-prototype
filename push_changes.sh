#!/bin/bash
# Script לעדכון כל השינויים ב-GitHub

# 1️⃣ מציג אילו קבצים השתנו
git status

# 2️⃣ מוסיף את כל הקבצים ששונו ל-staging
git add .

# 3️⃣ שואל אותך על הודעת commit
read -p "הכנסי הודעת commit: " commit_msg

# 4️⃣ יוצר commit עם ההודעה שלך
git commit -m "$commit_msg"

# 5️⃣ שולח את השינויים ל-GitHub
git push

echo "All changes pushed to GitHub!"