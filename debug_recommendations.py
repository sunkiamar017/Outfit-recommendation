#!/usr/bin/env python3
"""
Debug the recommendation logic
"""

import pandas as pd
import json

def debug_data_loading():
    """Debug data loading and content"""
    print("🔍 Debugging data loading...")
    
    try:
        df = pd.read_parquet("app/data/processed_data.parquet")
        print(f"✅ Data loaded successfully!")
        print(f"📊 Total records: {len(df)}")
        print(f"📋 Columns: {list(df.columns)}")
        
        # Check for missing columns
        required_columns = ['basecolour', 'articletype', 'gender', 'usage']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        if missing_columns:
            print(f"❌ Missing columns: {missing_columns}")
            return None
        else:
            print(f"✅ All required columns present")
        
        # Check data samples
        print(f"\n📝 Sample data:")
        print(df.head(3).to_string())
        
        # Check unique values
        print(f"\n🎨 Unique colors: {df['basecolour'].unique()[:10]}")
        print(f"👔 Unique article types: {df['articletype'].unique()[:10]}")
        print(f"👥 Unique genders: {df['gender'].unique()}")
        print(f"🎯 Unique occasions: {df['usage'].unique()[:10]}")
        
        return df
        
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        return None

def debug_filtering_logic():
    """Debug the filtering logic"""
    print("\n🔍 Debugging filtering logic...")
    
    df = debug_data_loading()
    if df is None:
        return
    
    # Test the same request as the API
    height = 175
    weight = 70
    gender = "Men"  # Use the actual gender value from data
    occasion = "casual"
    color_preference = "blue"
    outfit_type = "tshirt"
    
    print(f"\n🎯 Testing filters:")
    print(f"   Height: {height}")
    print(f"   Weight: {weight}")
    print(f"   Gender: {gender}")
    print(f"   Occasion: {occasion}")
    print(f"   Color: {color_preference}")
    print(f"   Outfit type: {outfit_type}")
    
    # Step 1: Filter by gender
    print(f"\n1️⃣ Filtering by gender '{gender}'...")
    gender_mask = df["gender"].str.lower() == gender.lower()
    filtered = df[gender_mask]
    print(f"   Records after gender filter: {len(filtered)}")
    
    if len(filtered) == 0:
        print(f"   ❌ No records found for gender '{gender}'")
        print(f"   Available genders: {df['gender'].unique()}")
        return
    
    # Step 2: Filter by occasion
    print(f"\n2️⃣ Filtering by occasion '{occasion}'...")
    occasion_mask = filtered["usage"].str.lower() == occasion.lower()
    filtered = filtered[occasion_mask]
    print(f"   Records after occasion filter: {len(filtered)}")
    
    if len(filtered) == 0:
        print(f"   ❌ No records found for occasion '{occasion}'")
        print(f"   Available occasions: {df['usage'].unique()[:10]}")
        return
    
    # Step 3: Filter by color preference
    print(f"\n3️⃣ Filtering by color '{color_preference}'...")
    color_mask = filtered["basecolour"].str.lower() == color_preference.lower()
    filtered = filtered[color_mask]
    print(f"   Records after color filter: {len(filtered)}")
    
    if len(filtered) == 0:
        print(f"   ❌ No records found for color '{color_preference}'")
        print(f"   Available colors: {df['basecolour'].unique()[:20]}")
        return
    
    # Step 4: Filter by outfit type
    print(f"\n4️⃣ Filtering by outfit type '{outfit_type}'...")
    outfit_type_map = {"tshirt": "tshirts", "shirt": "shirts"}
    mapped_type = outfit_type_map.get(outfit_type.lower(), outfit_type.lower())
    outfit_mask = filtered["articletype"].str.lower() == mapped_type
    filtered = filtered[outfit_mask]
    print(f"   Records after outfit type filter: {len(filtered)}")
    
    if len(filtered) == 0:
        print(f"   ❌ No records found for outfit type '{outfit_type}' (mapped to '{mapped_type}')")
        print(f"   Available outfit types: {df['articletype'].unique()[:20]}")
        return
    
    print(f"\n✅ Final filtered records: {len(filtered)}")
    if len(filtered) > 0:
        print(f"📝 Sample filtered records:")
        print(filtered[['basecolour', 'articletype', 'gender', 'usage']].head().to_string())

if __name__ == "__main__":
    debug_filtering_logic()
