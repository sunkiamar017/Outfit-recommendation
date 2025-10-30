from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import pandas as pd
import json
import cv2
import numpy as np
from PIL import Image
from io import BytesIO

app = FastAPI(title="Outfit Recommendation API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "*",  # Allow all origins for development
        "http://localhost:3000",  # React development server
        "https://localhost:3000",  # React development server with HTTPS
        "https://*.vercel.app",  # Vercel deployments
        "https://*.netlify.app",  # Netlify deployments
        "https://*.github.io",  # GitHub Pages
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# ---------- Load Data on Startup ----------
@app.on_event("startup")
def load_data():
    global processed_data, skin_tones_palette, skin_tone_color_mapping

    processed_data = pd.read_parquet("data/processed_data.parquet")

    with open("data/skin_tones.json", "r") as f:
        skin_tones_palette = json.load(f)

    with open("data/skin_tone_to_color_mapping.json", "r") as f:
        skin_tone_color_mapping = json.load(f)

    print("✅ Data loaded successfully!")


# ---------- Utility: Detect Dominant Skin Tone ----------
def detect_skin_tone(image_bytes):
    # Convert to NumPy array
    image = Image.open(BytesIO(image_bytes)).convert("RGB")
    img_np = np.array(image)

    # Resize for speed
    img_resized = cv2.resize(img_np, (100, 100))

    # Convert to Lab color space for better skin detection
    img_lab = cv2.cvtColor(img_resized, cv2.COLOR_RGB2LAB)
    avg_color = np.mean(img_lab.reshape(-1, 3), axis=0)

    # Convert back to RGB for comparison
    avg_rgb = cv2.cvtColor(np.uint8([[avg_color]]), cv2.COLOR_LAB2RGB)[0][0]

    # Find nearest skin tone hex in palette
    def rgb_to_hex(rgb): return '#%02x%02x%02x' % tuple(int(x) for x in rgb)

    user_tone_hex = rgb_to_hex(avg_rgb)

    # Simple nearest color match
    closest_tone = min(skin_tones_palette.keys(),
                       key=lambda c: np.linalg.norm(np.array(
                           tuple(int(c[i:i+2], 16) for i in (1, 3, 5))) - avg_rgb))

    return closest_tone


# ---------- Pydantic Models ----------
class OutfitRequest(BaseModel):
    height: float
    weight: float
    gender: str
    occasion: str
    color_preference: Optional[str] = None
    outfit_type: Optional[str] = None


class OutfitItem(BaseModel):
    product_id: int
    product_name: str
    baseColour: str
    category: str  # topwear, bottomwear, footwear


class CompleteOutfit(BaseModel):
    outfit_id: int
    score: float
    topwear: Optional[OutfitItem]
    bottomwear: Optional[OutfitItem]
    footwear: Optional[OutfitItem]
    description: str


# ---------- Color Coordination Rules ----------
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

# ---------- Core Recommendation Logic ----------
def create_complete_outfits(user_params: OutfitRequest, skin_tone_hex=None):
    """Create complete outfit combinations with improved color coordination"""
    df = processed_data.copy()

    # Normalize gender: handle 'male' -> 'men', 'female' -> 'women'
    gender_normalized = user_params.gender.lower()
    if gender_normalized == 'male':
        gender_normalized = 'men'
    elif gender_normalized == 'female':
        gender_normalized = 'women'
    
    # Filter by gender
    df = df[df['gender'].str.lower() == gender_normalized]
    
    # Filter by occasion - handle partial matching
    occasion_lower = user_params.occasion.lower()
    if occasion_lower == 'formal':
        df = df[df['usage'].str.lower() == 'formal']
    elif occasion_lower == 'casual':
        df = df[df['usage'].str.lower() == 'casual']
    else:
        df = df[df['usage'].str.lower().str.contains(occasion_lower)]

    # Add category information
    df['category'] = df.apply(lambda row: get_item_category(row['mastercategory'], row['subcategory']), axis=1)

    # Get all available items by category first
    all_topwear = df[df['category'] == 'topwear']
    all_bottomwear = df[df['category'] == 'bottomwear']
    all_footwear = df[df['category'] == 'footwear']

    # Determine primary color strategy
    primary_color = None
    if user_params.color_preference and user_params.color_preference.lower() != 'null':
        color_pref = user_params.color_preference.lower()
        if color_pref == 'navy':
            color_pref = 'navy blue'
        primary_color = color_pref
    elif skin_tone_hex:
        skin_colors = [c.lower() for c in skin_tone_color_mapping.get(skin_tone_hex, [])]
        if skin_colors:
            primary_color = skin_colors[0]  # Use first recommended color

    if not primary_color:
        primary_color = 'blue'  # Default primary color to match available colors

    # Get complementary colors
    complementary_colors = get_complementary_colors(primary_color)
    all_colors = [primary_color] + complementary_colors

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

    # Ensure we have enough items for variety
    min_items_needed = 5
    if len(topwear_items) < min_items_needed:
        # Add more items from complementary colors
        additional_tops = all_topwear[~all_topwear.index.isin(topwear_items.index)]
        additional_tops = additional_tops[additional_tops['basecolour'].str.lower().isin(all_colors)]
        topwear_items = pd.concat([topwear_items, additional_tops]).head(min_items_needed * 2)

    if len(bottomwear_items) < min_items_needed:
        additional_bottoms = all_bottomwear[~all_bottomwear.index.isin(bottomwear_items.index)]
        additional_bottoms = additional_bottoms[additional_bottoms['basecolour'].str.lower().isin(all_colors)]
        bottomwear_items = pd.concat([bottomwear_items, additional_bottoms]).head(min_items_needed * 2)

    if len(footwear_items) < min_items_needed:
        additional_shoes = all_footwear[~all_footwear.index.isin(footwear_items.index)]
        additional_shoes = additional_shoes[additional_shoes['basecolour'].str.lower().isin(all_colors)]
        footwear_items = pd.concat([footwear_items, additional_shoes]).head(min_items_needed * 2)

    # Create outfit combinations
    outfits = []

    # Generate 5 different outfit combinations
    for i in range(5):
        outfit_items = {}
        color_score = 0.0
        
        # Select topwear
        if len(topwear_items) > 0:
            top = topwear_items.iloc[i % len(topwear_items)]
            top_color = str(top['basecolour']).lower()
            
            outfit_items['topwear'] = OutfitItem(
                product_id=int(top['id']),
                product_name=f"{top['subcategory']} - {top['articletype']}",
                baseColour=top['basecolour'],
                category='topwear'
            )
            
            # Bonus if it's the preferred primary color
            if top_color == primary_color:
                color_score += 0.3
        else:
            continue  # Skip if no topwear available

        # Select bottomwear with different color from topwear
        if len(bottomwear_items) > 0:
            # Prefer bottomwear in complementary colors that differ from topwear
            available_bottoms = bottomwear_items.copy()
            if 'topwear' in outfit_items:
                # Avoid same color as topwear
                available_bottoms = available_bottoms[
                    available_bottoms['basecolour'].str.lower() != top_color
                ]
            
            if len(available_bottoms) > 0:
                bottom = available_bottoms.iloc[i % len(available_bottoms)]
                bottom_color = str(bottom['basecolour']).lower()
                
                outfit_items['bottomwear'] = OutfitItem(
                    product_id=int(bottom['id']),
                    product_name=f"{bottom['subcategory']} - {bottom['articletype']}",
                    baseColour=bottom['basecolour'],
                    category='bottomwear'
                )
                
                # Bonus for good color coordination
                if bottom_color in complementary_colors:
                    color_score += 0.2
            else:
                # Fallback to any bottomwear
                bottom = bottomwear_items.iloc[i % len(bottomwear_items)]
                outfit_items['bottomwear'] = OutfitItem(
                    product_id=int(bottom['id']),
                    product_name=f"{bottom['subcategory']} - {bottom['articletype']}",
                    baseColour=bottom['basecolour'],
                    category='bottomwear'
                )

        # Select footwear
        if len(footwear_items) > 0:
            # Try to match footwear with bottomwear or use complementary colors
            available_footwear = footwear_items.copy()
            
            if 'bottomwear' in outfit_items:
                bottom_color = str(outfit_items['bottomwear'].baseColour).lower()
                # Try to find footwear that matches or complements bottomwear
                matching_footwear = available_footwear[
                    (available_footwear['basecolour'].str.lower() == bottom_color) |
                    (available_footwear['basecolour'].str.lower().isin(complementary_colors))
                ]
                if len(matching_footwear) > 0:
                    foot = matching_footwear.iloc[i % len(matching_footwear)]
                    color_score += 0.1
                else:
                    foot = available_footwear.iloc[i % len(available_footwear)]
            else:
                foot = available_footwear.iloc[i % len(available_footwear)]
            
            outfit_items['footwear'] = OutfitItem(
                product_id=int(foot['id']),
                product_name=f"{foot['subcategory']} - {foot['articletype']}",
                baseColour=foot['basecolour'],
                category='footwear'
            )

        # Ensure we have at least topwear and bottomwear for a complete outfit
        if 'topwear' not in outfit_items or 'bottomwear' not in outfit_items:
            continue

        # Create outfit description
        description_parts = []
        if 'topwear' in outfit_items:
            description_parts.append(f"Topwear - {outfit_items['topwear'].product_name} ({outfit_items['topwear'].baseColour})")
        if 'bottomwear' in outfit_items:
            description_parts.append(f"Bottomwear - {outfit_items['bottomwear'].product_name} ({outfit_items['bottomwear'].baseColour})")
        if 'footwear' in outfit_items:
            description_parts.append(f"Shoes - {outfit_items['footwear'].product_name} ({outfit_items['footwear'].baseColour})")
        
        description = " | ".join(description_parts)

        # Calculate outfit score
        base_score = 0.7  # Base score for having a complete outfit
        variety_bonus = (i * 0.02)  # Small variety bonus
        final_score = base_score + color_score + variety_bonus

        outfit = CompleteOutfit(
            outfit_id=i + 1,
            score=min(final_score, 1.0),
            topwear=outfit_items.get('topwear'),
            bottomwear=outfit_items.get('bottomwear'),
            footwear=outfit_items.get('footwear'),
            description=description
        )
        
        outfits.append(outfit)

    # Sort by score and return top 5
    outfits.sort(key=lambda x: x.score, reverse=True)
    return outfits[:5]


# ---------- API Endpoint ----------
@app.post("/recommend_outfit", response_model=List[CompleteOutfit])
async def recommend_outfit_endpoint(request: OutfitRequest):
    """Generate outfit recommendations based on user parameters"""
    
    outfits = create_complete_outfits(request)
    return outfits


@app.post("/recommend_outfit_with_image", response_model=List[CompleteOutfit])
async def recommend_outfit_with_image_endpoint(
    height: float = Form(...),
    weight: float = Form(...),
    gender: str = Form(...),
    occasion: str = Form(...),
    color_preference: Optional[str] = Form(None),
    outfit_type: Optional[str] = Form(None),
    image: Optional[UploadFile] = File(None)
):
    """Generate outfit recommendations with image-based skin tone detection"""
    
    skin_tone_hex = None
    if image:
        image_bytes = await image.read()
        skin_tone_hex = detect_skin_tone(image_bytes)

    user_params = OutfitRequest(
        height=height,
        weight=weight,
        gender=gender,
        occasion=occasion,
        color_preference=color_preference,
        outfit_type=outfit_type
    )

    outfits = create_complete_outfits(user_params, skin_tone_hex)
    return outfits


@app.get("/")
def home():
    return {"message": "Welcome to the Outfit Recommendation API!"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "outfit-recommender-api"}
