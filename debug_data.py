import pandas as pd

# Load the data
processed_data = pd.read_parquet('app/data/processed_data.parquet')

print("=== DATA INSPECTION ===")
print(f"Total records: {len(processed_data)}")
print(f"Columns: {list(processed_data.columns)}")
print()

print("=== GENDER VALUES ===")
print(processed_data['gender'].value_counts())
print()

print("=== USAGE VALUES (first 20) ===")
print(processed_data['usage'].value_counts().head(20))
print()

print("=== COLOR VALUES (first 20) ===")
print(processed_data['basecolour'].value_counts().head(20))
print()

print("=== TEST YOUR FILTER ===")
# Test your exact filters
test_gender = 'male'
test_occasion = 'formal'
test_color = 'navy'

print(f"Testing with: gender={test_gender}, occasion={test_occasion}, color={test_color}")

# Check gender filter
gender_match = processed_data['gender'].str.lower() == test_gender.lower()
print(f"Gender filter matches: {gender_match.sum()} records")

# Check occasion filter  
occasion_match = processed_data['usage'].str.lower().str.contains(test_occasion.lower())
print(f"Occasion filter matches: {occasion_match.sum()} records")

# Check color filter
color_match = processed_data['basecolour'].str.lower() == test_color.lower()
print(f"Color filter matches: {color_match.sum()} records")

# Combined filter
combined = gender_match & occasion_match & color_match
print(f"Combined filter matches: {combined.sum()} records")

if combined.sum() == 0:
    print("\n=== SUGGESTIONS ===")
    print("Try these alternatives:")
    print("- gender: 'men' instead of 'male'")
    print("- occasion: check the usage values above")
    print("- color: check the color values above")
