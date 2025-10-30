import pandas as pd
import json

# Load the same data as the API
print("🔍 Loading data...")
processed_data = pd.read_parquet("app/data/processed_data.parquet")

with open("app/data/skin_tones.json", "r") as f:
    skin_tones_palette = json.load(f)

with open("app/data/skin_tone_to_color_mapping.json", "r") as f:
    skin_tone_color_mapping = json.load(f)

print("✅ Data loaded successfully!")

# Test the exact same parameters as the API call
class OutfitRequest:
    def __init__(self, height, weight, gender, occasion, color_preference=None, outfit_type=None):
        self.height = height
        self.weight = weight
        self.gender = gender
        self.occasion = occasion
        self.color_preference = color_preference
        self.outfit_type = outfit_type

# Create the same request as the test
user_params = OutfitRequest(
    height=175,
    weight=70,
    gender="male",
    occasion="casual",
    color_preference="blue",
    outfit_type="tshirt"
)

print(f"\n🎯 Testing with parameters:")
print(f"   Height: {user_params.height}")
print(f"   Weight: {user_params.weight}")
print(f"   Gender: {user_params.gender}")
print(f"   Occasion: {user_params.occasion}")
print(f"   Color: {user_params.color_preference}")
print(f"   Outfit type: {user_params.outfit_type}")

# Test the filtering logic step by step
df = processed_data.copy()

print(f"\n📊 Starting with {len(df)} total records")

# Normalize gender: handle 'male' -> 'men', 'female' -> 'women'
gender_normalized = user_params.gender.lower()
if gender_normalized == 'male':
    gender_normalized = 'men'
elif gender_normalized == 'female':
    gender_normalized = 'women'

print(f"🔍 Normalized gender: '{gender_normalized}'")

# Filter by gender
df = df[df['gender'].str.lower() == gender_normalized]
print(f"📊 After gender filter: {len(df)} records")

# Filter by occasion - handle partial matching
occasion_lower = user_params.occasion.lower()
print(f"🔍 Filtering by occasion: '{occasion_lower}'")

if occasion_lower == 'formal':
    df = df[df['usage'].str.lower() == 'formal']
elif occasion_lower == 'casual':
    df = df[df['usage'].str.lower() == 'casual']
else:
    df = df[df['usage'].str.lower().str.contains(occasion_lower)]

print(f"📊 After occasion filter: {len(df)} records")

# Add category information
def get_item_category(mastercategory, subcategory):
    """Determine if item is topwear, bottomwear, or footwear"""
    mastercat = str(mastercategory).lower()
    subcat = str(subcategory).lower()
    
    if 'footwear' in mastercat or 'shoes' in subcat or 'sandals' in subcat or 'boots' in subcat or 'flip flops' in subcat:
        return 'footwear'
    elif 'bottomwear' in subcat or 'trousers' in subcat or 'jeans' in subcat or 'pants' in subcat or 'shorts' in subcat:
        return 'bottomwear'
    elif 'topwear' in subcat or 'shirt' in subcat or 't-shirt' in subcat or 'tshirts' in subcat or 'top' in subcat or 'kurta' in subcat:
        return 'topwear'
    else:
        return 'topwear'  # Default to topwear for unknown categories

df['category'] = df.apply(lambda row: get_item_category(row['mastercategory'], row['subcategory']), axis=1)

print(f"📊 Categories added:")
print(f"   Topwear: {len(df[df['category'] == 'topwear'])}")
print(f"   Bottomwear: {len(df[df['category'] == 'bottomwear'])}")
print(f"   Footwear: {len(df[df['category'] == 'footwear'])}")

# Get all available items by category first
all_topwear = df[df['category'] == 'topwear']
all_bottomwear = df[df['category'] == 'bottomwear']
all_footwear = df[df['category'] == 'footwear']

print(f"\n🎨 Available items by category:")
print(f"   Topwear: {len(all_topwear)}")
print(f"   Bottomwear: {len(all_bottomwear)}")
print(f"   Footwear: {len(all_footwear)}")

# Determine primary color strategy
primary_color = None
if user_params.color_preference and user_params.color_preference.lower() != 'null':
    color_pref = user_params.color_preference.lower()
    if color_pref == 'navy':
        color_pref = 'navy blue'
    primary_color = color_pref
elif False:  # skin_tone_hex (not testing this)
    pass

if not primary_color:
    primary_color = 'blue'  # Default primary color to match available colors

print(f"\n🎨 Primary color: '{primary_color}'")

# Get complementary colors
def get_complementary_colors(primary_color):
    """Get colors that complement the primary color"""
    color_combinations = {
        'white': ['black', 'navy blue', 'grey', 'beige', 'brown'],
        'black': ['white', 'grey', 'beige', 'cream', 'navy blue'],
        'navy blue': ['white', 'beige', 'cream', 'grey', 'light blue'],
        'grey': ['white', 'black', 'navy blue', 'maroon', 'forest green'],
        'beige': ['navy blue', 'brown', 'white', 'cream', 'black'],
        'blue': ['white', 'beige', 'grey', 'navy blue', 'cream'],
        'red': ['white', 'black', 'grey', 'beige', 'navy blue'],
        'green': ['white', 'beige', 'brown', 'cream', 'grey'],
        'brown': ['white', 'beige', 'cream', 'navy blue', 'olive'],
        'pink': ['white', 'grey', 'navy blue', 'black', 'cream'],
        'purple': ['white', 'grey', 'black', 'cream', 'beige'],
        'orange': ['white', 'navy blue', 'grey', 'black', 'beige']
    }
    return color_combinations.get(primary_color.lower(), ['white', 'black', 'grey', 'beige'])

complementary_colors = get_complementary_colors(primary_color)
all_colors = [primary_color] + complementary_colors

print(f"🎨 Complementary colors: {complementary_colors}")
print(f"🎨 All available colors: {all_colors}")

# Filter items by color strategy
def get_items_by_color_strategy(items_df, is_primary_item=False):
    if is_primary_item and primary_color:
        # For primary item (usually topwear), prioritize the preferred color
        primary_items = items_df[items_df['basecolour'].str.lower() == primary_color]
        if len(primary_items) > 0:
            return primary_items
    
    # For other items, use complementary colors
    comp_items = items_df[items_df['basecolour'].str.lower().isin(complementary_colors)]
    if len(comp_items) > 0:
        return comp_items
    
    # Fallback to any item from our color palette
    palette_items = items_df[items_df['basecolour'].str.lower().isin(all_colors)]
    if len(palette_items) > 0:
        return palette_items
        
    # Final fallback to any item
    return items_df

# Get items with improved color coordination
topwear_items = get_items_by_color_strategy(all_topwear, is_primary_item=True)
bottomwear_items = get_items_by_color_strategy(all_bottomwear, is_primary_item=False)
footwear_items = get_items_by_color_strategy(all_footwear, is_primary_item=False)

print(f"\n🎨 Items after color filtering:")
print(f"   Topwear: {len(topwear_items)}")
print(f"   Bottomwear: {len(bottomwear_items)}")
print(f"   Footwear: {len(footwear_items)}")

if len(topwear_items) > 0:
    print(f"\n📝 Sample topwear items:")
    for i, item in topwear_items.head(3).iterrows():
        print(f"   {item['subcategory']} - {item['articletype']} ({item['basecolour']})")

if len(bottomwear_items) > 0:
    print(f"\n📝 Sample bottomwear items:")
    for i, item in bottomwear_items.head(3).iterrows():
        print(f"   {item['subcategory']} - {item['articletype']} ({item['basecolour']})")

if len(footwear_items) > 0:
    print(f"\n📝 Sample footwear items:")
    for i, item in footwear_items.head(3).iterrows():
        print(f"   {item['subcategory']} - {item['articletype']} ({item['basecolour']})")

print(f"\n✅ Can create outfits: {len(topwear_items) > 0 and len(bottomwear_items) > 0}")
