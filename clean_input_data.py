# 2. Clean Input Data

values = ["30", "45", "invalid", "100", "", "75"]

cleaned_values = []

for value in values:
    try:
        cleaned_values.append(int(value))
    except ValueError:
        continue

print(cleaned_values)
