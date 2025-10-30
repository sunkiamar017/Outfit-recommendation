import pandas as pd

# Load data
df = pd.read_parquet("app/data/processed_data.parquet")

print("🔍 Analyzing categories in the dataset...")

# Filter for men's casual items first
df_men_casual = df[(df['gender'].str.lower() == 'men') & (df['usage'].str.lower() == 'casual')]
print(f"📊 Men's casual items: {len(df_men_casual)}")

print(f"\n📋 Unique mastercategories: {df_men_casual['mastercategory'].unique()}")
print(f"📋 Unique subcategories: {df_men_casual['subcategory'].unique()}")
print(f"📋 Unique article types: {df_men_casual['articletype'].unique()}")

# Look for bottomwear items
print(f"\n🔍 Looking for bottomwear items...")

# Check various patterns that might indicate bottomwear
bottomwear_patterns = ['bottomwear', 'jeans', 'trousers', 'pants', 'shorts', 'bottom']

for pattern in bottomwear_patterns:
    master_matches = df_men_casual[df_men_casual['mastercategory'].str.lower().str.contains(pattern, na=False)]
    sub_matches = df_men_casual[df_men_casual['subcategory'].str.lower().str.contains(pattern, na=False)]
    article_matches = df_men_casual[df_men_casual['articletype'].str.lower().str.contains(pattern, na=False)]
    
    print(f"   Pattern '{pattern}':")
    print(f"     Mastercategory matches: {len(master_matches)}")
    print(f"     Subcategory matches: {len(sub_matches)}")
    print(f"     Articletype matches: {len(article_matches)}")
    
    if len(master_matches) > 0:
        print(f"     Mastercategory values: {master_matches['mastercategory'].unique()}")
    if len(sub_matches) > 0:
        print(f"     Subcategory values: {sub_matches['subcategory'].unique()}")
    if len(article_matches) > 0:
        print(f"     Articletype values: {article_matches['articletype'].unique()}")

# Show sample items that should be bottomwear
print(f"\n📝 Sample items that might be bottomwear:")
sample_bottomwear = df_men_casual[df_men_casual['articletype'].str.lower().isin(['jeans', 'trousers', 'pants', 'shorts'])]
for i, item in sample_bottomwear.head(5).iterrows():
    print(f"   {item['mastercategory']} - {item['subcategory']} - {item['articletype']} ({item['basecolour']})")
