# 5. Create a JSON File
# Problem statement: Store the given Python dictionary in profile.json using readable indentation.

# Input:

# profile = {"name": "Ravi", "skills": ["Python", "Git"], "active": True}
# Expected output (profile.json):

# {
#     "name": "Ravi",
#     "skills": [
#         "Python",
#         "Git"
#     ],
#     "active": true
# }

import json

profile = {"name": "Ravi", "skills": ["Python", "Git"], "active": True}
with open('profile.json', 'w', encoding='utf-8') as file:
    json.dump(profile, file, indent=4, ensure_ascii=False)