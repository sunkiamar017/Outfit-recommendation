# API Testing Guide for Outfit Recommendation

## Endpoint: `/recommend_outfit`
**Method:** POST  
**Content-Type:** multipart/form-data

## Required Parameters
- `height` (float): User height in cm
- `weight` (float): User weight in kg  
- `gender` (string): "men" or "women" (also accepts "male"/"female")
- `occasion` (string): Type of occasion

## Optional Parameters
- `color_preference` (string): Preferred color (e.g., "blue", "black", "red", "navy")
- `outfit_type` (string): Type of outfit
- `image` (file): User image for skin tone detection

---

## ✅ WORKING TEST CASES

### Test Case 1: Basic Request (Men, Casual)
```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/recommend_outfit' \
  -H 'accept: application/json' \
  -H 'Content-Type: multipart/form-data' \
  -F 'height=175.5' \
  -F 'weight=70.0' \
  -F 'gender=men' \
  -F 'occasion=casual'
```

### Test Case 2: Women with Color Preference
```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/recommend_outfit' \
  -H 'accept: application/json' \
  -H 'Content-Type: multipart/form-data' \
  -F 'height=165.0' \
  -F 'weight=55.0' \
  -F 'gender=women' \
  -F 'occasion=formal' \
  -F 'color_preference=black'
```

### Test Case 3: YOUR ORIGINAL TEST - NOW FIXED! 🎉
```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/recommend_outfit' \
  -H 'accept: application/json' \
  -H 'Content-Type: multipart/form-data' \
  -F 'height=182' \
  -F 'weight=78' \
  -F 'gender=male' \
  -F 'occasion=formal' \
  -F 'color_preference=navy' \
  -F 'outfit_type=null' \
  -F 'image=@amar test1.jpg;type=image/jpeg'
```

### Test Case 4: Women Party Outfit
```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/recommend_outfit' \
  -H 'accept: application/json' \
  -H 'Content-Type: multipart/form-data' \
  -F 'height=162.5' \
  -F 'weight=52.0' \
  -F 'gender=women' \
  -F 'occasion=party' \
  -F 'color_preference=red'
```

### Test Case 5: Men Sports Outfit
```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/recommend_outfit' \
  -H 'accept: application/json' \
  -H 'Content-Type: multipart/form-data' \
  -F 'height=178.0' \
  -F 'weight=72.0' \
  -F 'gender=men' \
  -F 'occasion=sports'
```

### Test Case 6: Women Casual with White
```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/recommend_outfit' \
  -H 'accept: application/json' \
  -H 'Content-Type: multipart/form-data' \
  -F 'height=168.0' \
  -F 'weight=58.0' \
  -F 'gender=women' \
  -F 'occasion=casual' \
  -F 'color_preference=white'
```

---

## 🔧 FIXES APPLIED

The API has been updated to handle:

1. **Gender Normalization**: 
   - `male` → `men`
   - `female` → `women`

2. **Color Aliases**:
   - `navy` → `navy blue`

3. **Null Handling**:
   - `outfit_type=null` is properly ignored

4. **Exact Occasion Matching**:
   - `formal` matches exactly
   - `casual` matches exactly
   - Other occasions use partial matching

---

## 📊 Available Data Values

### Gender Options
- `"men"` or `"male"` ✅
- `"women"` or `"female"` ✅

### Confirmed Occasion Types
- `"casual"` (17,924 items)
- `"sports"` (3,502 items) 
- `"ethnic"` (2,964 items)
- `"formal"` (1,826 items)
- `"smart casual"` (39 items)
- `"party"` (24 items)

### Confirmed Colors (Top 20)
- `"black"` (5,432 items)
- `"white"` (3,643 items)
- `"blue"` (3,486 items)
- `"grey"` (1,908 items)
- `"brown"` (1,816 items)
- `"red"` (1,458 items)
- `"green"` (1,442 items)
- `"navy blue"` (1,264 items) ← Use "navy" in API
- `"purple"` (1,005 items)
- `"pink"` (903 items)
- `"yellow"` (506 items)
- `"beige"` (482 items)
- `"maroon"` (330 items)
- `"orange"` (315 items)
- `"multi"` (282 items)
- `"cream"` (253 items)
- `"olive"` (252 items)

---

## 🎯 Expected Response Format

```json
[
  {
    "product_id": 23072,
    "product_name": "Apparel - Bottomwear - Trousers",
    "baseColour": "Navy Blue",
    "usage": "Formal",
    "score": 0.999
  },
  {
    "product_id": 26396,
    "product_name": "Apparel - Topwear - Shirts",
    "baseColour": "Navy Blue",
    "usage": "Formal",
    "score": 0.996
  }
]
```

---

## 🖼️ Image Upload Testing

For testing with image upload (skin tone detection):

1. Prepare a clear face photo (JPG/PNG)
2. Use the `-F 'image=@your_image.jpg;type=image/jpeg'` parameter
3. The API will detect skin tone and recommend colors accordingly

---

## 🚨 Error Scenarios to Test

1. **Invalid gender**: `gender=other` → Should return empty results
2. **Invalid occasion**: `occasion=invalid` → Should return empty results  
3. **Invalid colors**: `color_preference=neon` → Should return empty results
4. **Missing required fields**: Remove height, weight, gender, or occasion
5. **Invalid data types**: Use strings instead of numbers for height/weight

---

## ⚡ Performance Testing

Test with multiple concurrent requests to check:
- Response time (< 2 seconds expected)
- Data loading efficiency  
- Memory usage during filtering operations

---

## 🐛 Debugging Tips

If you get empty response `[]`:

1. Check gender spelling (`men`/`women` or `male`/`female`)
2. Check occasion spelling (`casual`, `formal`, `sports`, etc.)
3. Check color spelling (use `navy` instead of `navy blue`)
4. Try without color preference first
5. Check that your image file exists and is accessible
