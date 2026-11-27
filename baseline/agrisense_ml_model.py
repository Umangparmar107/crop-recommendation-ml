import math

# ─────────────────────────────────────────────────────────────────────────────
# CROP DATASET
# Each entry: [N, P, K, Temp(°C), Humidity(%), pH, Rainfall(mm/season)]
# Source: ICAR Soil Health Card norms, Agropedia India, NRAA Agro-climatic data
# Feature order is FIXED: [N, P, K, temp, humidity, pH, rainfall]
# ─────────────────────────────────────────────────────────────────────────────
CROP_DATASET = [

    # ── Cereals ──────────────────────────────────────────────────────────────
    # Rice: high N, medium P/K, warm+humid, high rainfall, slightly acidic
    {"features": [80,  40,  40,  25.0, 82.0, 6.5, 220.0], "label": "Rice"},
    {"features": [75,  45,  35,  26.0, 80.0, 6.2, 200.0], "label": "Rice"},
    {"features": [90,  42,  45,  24.0, 85.0, 6.8, 240.0], "label": "Rice"},
    {"features": [70,  38,  38,  27.0, 78.0, 6.0, 180.0], "label": "Rice"},
    {"features": [85,  40,  42,  23.0, 88.0, 6.5, 250.0], "label": "Rice"},

    # Maize: high N, medium P, low K, warm/cool, moderate humidity
    {"features": [100, 50,  20,  23.0, 65.0, 6.2,  80.0], "label": "Maize"},
    {"features": [ 95, 45,  25,  25.0, 60.0, 6.5,  90.0], "label": "Maize"},
    {"features": [105, 55,  18,  21.0, 70.0, 5.8,  75.0], "label": "Maize"},
    {"features": [ 90, 48,  22,  22.0, 62.0, 6.3,  85.0], "label": "Maize"},

    # Wheat: medium-high N, cool temp (10–20°C), low humidity, low rainfall, neutral pH
    {"features": [ 90, 50,  35,  15.0, 45.0, 6.5,  60.0], "label": "Wheat"},
    {"features": [ 85, 45,  40,  18.0, 50.0, 6.2,  50.0], "label": "Wheat"},
    {"features": [ 95, 55,  30,  13.0, 40.0, 6.8,  70.0], "label": "Wheat"},
    {"features": [ 80, 52,  38,  16.0, 48.0, 6.4,  55.0], "label": "Wheat"},

    # Barley: medium N/P/K, cool, dry, tolerates salinity/alkalinity
    {"features": [ 70, 35,  30,  15.0, 45.0, 6.8,  45.0], "label": "Barley"},
    {"features": [ 65, 40,  25,  17.0, 42.0, 7.0,  40.0], "label": "Barley"},
    {"features": [ 75, 30,  35,  13.0, 48.0, 7.2,  50.0], "label": "Barley"},
    {"features": [ 68, 38,  28,  14.0, 44.0, 7.0,  42.0], "label": "Barley"},

    # Pearl Millet: moderate N, very warm, dry, sandy soils, drought-tolerant
    {"features": [ 80, 40,  40,  30.0, 52.0, 7.0,  45.0], "label": "Pearl Millet"},
    {"features": [ 75, 45,  35,  32.0, 48.0, 6.8,  40.0], "label": "Pearl Millet"},
    {"features": [ 85, 35,  45,  28.0, 55.0, 7.2,  50.0], "label": "Pearl Millet"},
    {"features": [ 78, 42,  38,  29.0, 50.0, 7.0,  42.0], "label": "Pearl Millet"},

    # Sorghum: moderate N, very warm, drought-tolerant, black cotton soils
    {"features": [ 80, 40,  30,  28.0, 55.0, 6.5,  50.0], "label": "Sorghum"},
    {"features": [ 75, 45,  25,  30.0, 50.0, 6.2,  45.0], "label": "Sorghum"},
    {"features": [ 85, 35,  35,  26.0, 58.0, 6.8,  55.0], "label": "Sorghum"},
    {"features": [ 78, 42,  28,  27.0, 54.0, 6.5,  48.0], "label": "Sorghum"},

    # Finger Millet (Ragi): low-medium N, acidic red soils, warm-humid, moderate rain
    {"features": [ 60, 30,  30,  26.0, 72.0, 5.5, 100.0], "label": "Finger Millet"},
    {"features": [ 55, 35,  25,  27.0, 68.0, 5.2,  90.0], "label": "Finger Millet"},
    {"features": [ 65, 25,  35,  25.0, 74.0, 5.8, 110.0], "label": "Finger Millet"},
    {"features": [ 58, 32,  28,  26.0, 70.0, 5.5, 105.0], "label": "Finger Millet"},
    {"features": [ 62, 28,  32,  27.0, 72.0, 5.6,  95.0], "label": "Finger Millet"},

    # Oats: cool-season, moderate N/P, good moisture
    {"features": [ 60, 40,  30,  15.0, 60.0, 6.0,  60.0], "label": "Oats"},
    {"features": [ 55, 45,  25,  17.0, 55.0, 5.8,  55.0], "label": "Oats"},
    {"features": [ 65, 35,  35,  13.0, 62.0, 6.2,  65.0], "label": "Oats"},

    # ── Pulses ────────────────────────────────────────────────────────────────
    # Chickpea: low N (N-fixing), high P/K, cool-dry, alkaline soils
    {"features": [ 40, 60,  80,  20.0, 58.0, 7.0,  45.0], "label": "Chickpea"},
    {"features": [ 35, 65,  75,  18.0, 55.0, 6.8,  40.0], "label": "Chickpea"},
    {"features": [ 45, 55,  85,  22.0, 62.0, 7.2,  50.0], "label": "Chickpea"},
    {"features": [ 38, 58,  78,  19.0, 58.0, 7.0,  42.0], "label": "Chickpea"},

    # Pigeon Pea (Tur/Arhar): low N, warm, well-drained
    {"features": [ 20, 60,  80,  27.0, 70.0, 6.5, 100.0], "label": "Pigeon Pea"},
    {"features": [ 15, 65,  75,  29.0, 68.0, 6.2,  90.0], "label": "Pigeon Pea"},
    {"features": [ 25, 55,  85,  25.0, 72.0, 6.8, 110.0], "label": "Pigeon Pea"},

    # Lentil: low N, cool, dry, loamy
    {"features": [ 20, 50,  50,  18.0, 58.0, 6.5,  45.0], "label": "Lentil"},
    {"features": [ 15, 55,  45,  16.0, 55.0, 6.2,  40.0], "label": "Lentil"},
    {"features": [ 25, 45,  55,  20.0, 62.0, 6.8,  50.0], "label": "Lentil"},

    # Green Gram (Moong): low N, warm, moderate humidity
    {"features": [ 20, 50,  50,  28.0, 72.0, 6.5,  80.0], "label": "Green Gram"},
    {"features": [ 15, 55,  45,  30.0, 70.0, 6.2,  70.0], "label": "Green Gram"},
    {"features": [ 25, 45,  55,  26.0, 74.0, 6.8,  90.0], "label": "Green Gram"},

    # Black Gram (Urad): low N, warm-humid
    {"features": [ 20, 50,  50,  28.0, 78.0, 6.5,  90.0], "label": "Black Gram"},
    {"features": [ 15, 55,  45,  30.0, 75.0, 6.2,  80.0], "label": "Black Gram"},
    {"features": [ 25, 45,  55,  26.0, 80.0, 6.8, 100.0], "label": "Black Gram"},

    # Kidney Beans: cool hills, low N
    {"features": [ 30, 60,  50,  18.0, 65.0, 6.0,  60.0], "label": "Kidney Beans"},
    {"features": [ 25, 65,  45,  16.0, 62.0, 5.8,  55.0], "label": "Kidney Beans"},
    {"features": [ 35, 55,  55,  20.0, 68.0, 6.2,  65.0], "label": "Kidney Beans"},

    # ── Cash / Fibre Crops ────────────────────────────────────────────────────
    # Cotton: high N, warm, alkaline black soil, low-moderate rainfall
    {"features": [120, 40,  20,  28.0, 55.0, 7.5,  75.0], "label": "Cotton"},
    {"features": [110, 45,  15,  26.0, 50.0, 7.2,  60.0], "label": "Cotton"},
    {"features": [130, 38,  25,  30.0, 58.0, 7.8,  85.0], "label": "Cotton"},
    {"features": [115, 42,  18,  27.0, 52.0, 7.5,  70.0], "label": "Cotton"},

    # Sugarcane: very high N/P/K, warm, high humidity, high rainfall
    {"features": [150, 60,  80,  27.0, 72.0, 6.8, 150.0], "label": "Sugarcane"},
    {"features": [140, 55,  75,  25.0, 75.0, 6.5, 160.0], "label": "Sugarcane"},
    {"features": [160, 65,  85,  29.0, 70.0, 7.0, 140.0], "label": "Sugarcane"},
    {"features": [145, 58,  78,  26.0, 72.0, 6.8, 155.0], "label": "Sugarcane"},

    # Jute: high N, hot-humid, high rainfall, alluvial soil
    {"features": [ 80, 40,  40,  30.0, 82.0, 6.5, 180.0], "label": "Jute"},
    {"features": [ 75, 45,  35,  29.0, 85.0, 6.2, 170.0], "label": "Jute"},
    {"features": [ 85, 38,  45,  31.0, 80.0, 6.8, 190.0], "label": "Jute"},

    # Tobacco: high N/K, warm, moderate-good rainfall
    {"features": [100, 50,  80,  25.0, 68.0, 6.0, 110.0], "label": "Tobacco"},
    {"features": [ 90, 55,  75,  27.0, 65.0, 5.8, 100.0], "label": "Tobacco"},
    {"features": [110, 45,  85,  23.0, 70.0, 6.2, 120.0], "label": "Tobacco"},

    # Rubber: moderate N, very hot-humid, high rainfall, acidic laterite soils
    {"features": [ 60, 30,  50,  27.0, 88.0, 4.8, 250.0], "label": "Rubber"},
    {"features": [ 55, 35,  45,  28.0, 90.0, 4.5, 240.0], "label": "Rubber"},
    {"features": [ 65, 25,  55,  26.0, 85.0, 5.0, 260.0], "label": "Rubber"},

    # ── Oilseeds ──────────────────────────────────────────────────────────────
    # Groundnuts: low N (N-fixing), medium P/K, warm, sandy loam
    {"features": [ 30, 50,  30,  26.0, 62.0, 6.0,  70.0], "label": "Groundnuts"},
    {"features": [ 25, 55,  25,  28.0, 60.0, 5.8,  65.0], "label": "Groundnuts"},
    {"features": [ 35, 45,  35,  24.0, 64.0, 6.2,  75.0], "label": "Groundnuts"},
    {"features": [ 28, 52,  28,  27.0, 62.0, 6.0,  68.0], "label": "Groundnuts"},

    # Mustard: high N, cool, dry/low-rain, neutral-alkaline
    {"features": [ 80, 40,  30,  15.0, 50.0, 6.5,  40.0], "label": "Mustard"},
    {"features": [ 75, 45,  25,  17.0, 48.0, 6.2,  35.0], "label": "Mustard"},
    {"features": [ 85, 35,  35,  13.0, 52.0, 6.8,  45.0], "label": "Mustard"},
    {"features": [ 78, 42,  28,  14.0, 50.0, 6.5,  38.0], "label": "Mustard"},

    # Soybeans: low N, medium P/K, warm, well-drained
    {"features": [ 40, 60,  40,  25.0, 65.0, 6.2, 100.0], "label": "Soybeans"},
    {"features": [ 35, 65,  35,  26.0, 62.0, 6.0,  90.0], "label": "Soybeans"},
    {"features": [ 45, 55,  45,  24.0, 68.0, 6.5, 110.0], "label": "Soybeans"},

    # Sunflower: medium N/P/K, warm-mild, moderate humidity
    {"features": [ 80, 60,  40,  25.0, 60.0, 6.5,  60.0], "label": "Sunflower"},
    {"features": [ 75, 65,  35,  27.0, 55.0, 6.2,  55.0], "label": "Sunflower"},
    {"features": [ 85, 55,  45,  23.0, 62.0, 6.8,  65.0], "label": "Sunflower"},

    # Sesame: low N/P/K, very warm, dry, well-drained sandy soils
    {"features": [ 40, 30,  30,  30.0, 50.0, 6.5,  50.0], "label": "Sesame"},
    {"features": [ 35, 35,  25,  32.0, 48.0, 6.2,  45.0], "label": "Sesame"},
    {"features": [ 45, 25,  35,  28.0, 52.0, 6.8,  55.0], "label": "Sesame"},

    # Castor: medium N/P/K, warm-dry, deep loamy soils
    {"features": [ 80, 40,  60,  28.0, 58.0, 6.5,  60.0], "label": "Castor"},
    {"features": [ 75, 45,  55,  30.0, 55.0, 6.2,  55.0], "label": "Castor"},
    {"features": [ 85, 35,  65,  26.0, 60.0, 6.8,  65.0], "label": "Castor"},

    # Safflower: moderate N, warm-dry, deep well-drained soils, low rain
    {"features": [ 40, 30,  30,  22.0, 42.0, 7.0,  40.0], "label": "Safflower"},
    {"features": [ 35, 35,  25,  24.0, 40.0, 6.8,  35.0], "label": "Safflower"},
    {"features": [ 45, 25,  35,  20.0, 45.0, 7.2,  45.0], "label": "Safflower"},

    # ── Plantation / Beverage ─────────────────────────────────────────────────
    # Coffee: medium-high N, low P/K, mild temp (15–25°C), high humidity, acidic, moderate rain
    {"features": [ 55, 30,  38,  20.0, 72.0, 5.8, 160.0], "label": "Coffee"},
    {"features": [ 58, 28,  35,  18.0, 75.0, 5.5, 150.0], "label": "Coffee"},
    {"features": [ 52, 32,  42,  22.0, 70.0, 6.0, 170.0], "label": "Coffee"},
    {"features": [ 60, 25,  40,  21.0, 73.0, 5.8, 165.0], "label": "Coffee"},

    # Tea: high N, very humid, cool-mild, very acidic, high rainfall
    {"features": [110, 30,  40,  20.0, 82.0, 5.0, 250.0], "label": "Tea"},
    {"features": [100, 25,  45,  22.0, 85.0, 4.8, 240.0], "label": "Tea"},
    {"features": [120, 35,  35,  18.0, 80.0, 5.2, 260.0], "label": "Tea"},
    {"features": [105, 28,  38,  19.0, 83.0, 5.0, 255.0], "label": "Tea"},

    # Coconut: moderate N, very high K, very warm-humid, high rainfall, coastal
    {"features": [ 50, 30, 120,  27.0, 85.0, 6.2, 200.0], "label": "Coconut"},
    {"features": [ 45, 35, 110,  28.0, 88.0, 6.0, 190.0], "label": "Coconut"},
    {"features": [ 55, 25, 130,  26.0, 82.0, 6.5, 210.0], "label": "Coconut"},
    {"features": [ 48, 32, 115,  27.0, 86.0, 6.2, 205.0], "label": "Coconut"},

    # Cashew: low N/P, moderate K, warm-dry, laterite soils, acidic
    {"features": [ 40, 20,  50,  27.0, 68.0, 5.5, 120.0], "label": "Cashew"},
    {"features": [ 35, 25,  45,  28.0, 70.0, 5.2, 110.0], "label": "Cashew"},
    {"features": [ 45, 15,  55,  26.0, 66.0, 5.8, 130.0], "label": "Cashew"},

    # ── Fruits ────────────────────────────────────────────────────────────────
    # Mango: low N/P/K, very warm, moderate humidity, well-drained
    {"features": [ 30, 30,  30,  32.0, 52.0, 6.0, 120.0], "label": "Mango"},
    {"features": [ 25, 25,  35,  30.0, 50.0, 5.8, 110.0], "label": "Mango"},
    {"features": [ 35, 35,  25,  34.0, 54.0, 6.2, 130.0], "label": "Mango"},
    {"features": [ 28, 28,  28,  31.0, 52.0, 6.0, 118.0], "label": "Mango"},

    # Banana: very high N/P/K, warm-humid, high rainfall, heavy feeders
    {"features": [110, 90, 250,  28.0, 80.0, 6.0, 180.0], "label": "Banana"},
    {"features": [105, 95, 240,  26.0, 82.0, 5.8, 170.0], "label": "Banana"},
    {"features": [115, 85, 260,  30.0, 78.0, 6.2, 190.0], "label": "Banana"},
    {"features": [108, 88, 248,  27.0, 80.0, 6.0, 182.0], "label": "Banana"},

    # Orange: low-medium N, warm, moderate humidity, slightly acidic
    {"features": [ 40, 20,  25,  25.0, 60.0, 6.0,  90.0], "label": "Orange"},
    {"features": [ 35, 25,  22,  23.0, 62.0, 5.8,  80.0], "label": "Orange"},
    {"features": [ 45, 18,  28,  27.0, 58.0, 6.2, 100.0], "label": "Orange"},

    # Apple: cool-cold (10–20°C), moderate humidity, well-drained mountain soils
    {"features": [ 40, 30, 100,  14.0, 65.0, 6.0,  80.0], "label": "Apple"},
    {"features": [ 35, 25, 110,  12.0, 68.0, 5.8,  75.0], "label": "Apple"},
    {"features": [ 45, 35,  90,  16.0, 62.0, 6.2,  85.0], "label": "Apple"},
    {"features": [ 38, 28, 100,  13.0, 64.0, 6.0,  78.0], "label": "Apple"},

    # Grapes: medium N/K, warm-dry, well-drained, low humidity
    {"features": [ 50, 40, 120,  22.0, 55.0, 6.5,  60.0], "label": "Grapes"},
    {"features": [ 45, 45, 110,  24.0, 52.0, 6.2,  55.0], "label": "Grapes"},
    {"features": [ 55, 35, 130,  20.0, 58.0, 6.8,  65.0], "label": "Grapes"},

    # Pomegranate: medium N, warm-arid, drought-tolerant, alkaline-neutral
    {"features": [ 50, 30,  70,  30.0, 42.0, 7.0,  45.0], "label": "Pomegranate"},
    {"features": [ 45, 35,  65,  32.0, 40.0, 6.8,  40.0], "label": "Pomegranate"},
    {"features": [ 55, 25,  75,  28.0, 45.0, 7.2,  50.0], "label": "Pomegranate"},
    {"features": [ 48, 32,  68,  29.0, 42.0, 7.0,  43.0], "label": "Pomegranate"},

    # Papaya: high N/K, warm, moderate-high humidity, good drainage
    {"features": [ 90, 70, 120,  27.0, 70.0, 6.5, 140.0], "label": "Papaya"},
    {"features": [ 85, 75, 110,  29.0, 72.0, 6.2, 130.0], "label": "Papaya"},
    {"features": [ 95, 65, 130,  25.0, 68.0, 6.8, 150.0], "label": "Papaya"},

    # Watermelon: medium N, very warm, dry/low humidity, sandy soils
    {"features": [ 80, 40,  60,  30.0, 50.0, 6.0,  50.0], "label": "Watermelon"},
    {"features": [ 75, 45,  55,  32.0, 48.0, 5.8,  45.0], "label": "Watermelon"},
    {"features": [ 85, 35,  65,  28.0, 52.0, 6.2,  55.0], "label": "Watermelon"},

    # Guava: low-medium N, warm, adaptable soils
    {"features": [ 50, 30,  50,  28.0, 65.0, 6.0,  90.0], "label": "Guava"},
    {"features": [ 45, 35,  45,  30.0, 62.0, 5.8,  80.0], "label": "Guava"},
    {"features": [ 55, 25,  55,  26.0, 68.0, 6.2, 100.0], "label": "Guava"},

    # Pineapple: low-medium N, low P, high K, warm-humid, sandy-acidic
    {"features": [ 50, 20, 120,  27.0, 82.0, 5.5, 150.0], "label": "Pineapple"},
    {"features": [ 45, 25, 110,  28.0, 85.0, 5.2, 140.0], "label": "Pineapple"},
    {"features": [ 55, 15, 130,  26.0, 80.0, 5.8, 160.0], "label": "Pineapple"},

    # Jackfruit: low N/P, warm-humid, high rainfall
    {"features": [ 30, 20,  50,  28.0, 80.0, 6.0, 150.0], "label": "Jackfruit"},
    {"features": [ 25, 25,  45,  30.0, 82.0, 5.8, 140.0], "label": "Jackfruit"},
    {"features": [ 35, 15,  55,  26.0, 78.0, 6.2, 160.0], "label": "Jackfruit"},

    # Litchi: sub-tropical, medium N, cool-warm winters, humid, moderate rain
    {"features": [ 40, 30,  50,  22.0, 75.0, 6.5, 130.0], "label": "Litchi"},
    {"features": [ 35, 35,  45,  20.0, 72.0, 6.2, 120.0], "label": "Litchi"},
    {"features": [ 45, 25,  55,  24.0, 78.0, 6.8, 140.0], "label": "Litchi"},

    # Lemon: low-medium N, warm, moderate humidity, slightly acidic
    {"features": [ 40, 20,  25,  25.0, 60.0, 6.0,  90.0], "label": "Lemon"},
    {"features": [ 35, 25,  22,  27.0, 58.0, 5.8,  80.0], "label": "Lemon"},
    {"features": [ 45, 15,  28,  23.0, 62.0, 6.2, 100.0], "label": "Lemon"},

    # ── Vegetables ────────────────────────────────────────────────────────────
    # Potato: medium N, high P/K, cool (15–20°C), moderate humidity
    {"features": [ 60, 80, 120,  17.0, 75.0, 5.5,  80.0], "label": "Potato"},
    {"features": [ 55, 85, 115,  15.0, 78.0, 5.2,  70.0], "label": "Potato"},
    {"features": [ 65, 75, 125,  19.0, 72.0, 5.8,  90.0], "label": "Potato"},
    {"features": [ 58, 80, 118,  16.0, 75.0, 5.5,  78.0], "label": "Potato"},

    # Tomato: medium-high N/P/K, warm, moderate-good humidity
    {"features": [ 70, 50,  60,  22.0, 70.0, 6.2, 120.0], "label": "Tomato"},
    {"features": [ 65, 55,  55,  24.0, 72.0, 6.0, 110.0], "label": "Tomato"},
    {"features": [ 75, 45,  65,  20.0, 68.0, 6.4, 130.0], "label": "Tomato"},
    {"features": [ 68, 50,  58,  22.0, 70.0, 6.2, 118.0], "label": "Tomato"},

    # Onion: medium N/K, warm, low-moderate humidity
    {"features": [ 60, 40,  80,  22.0, 58.0, 6.5,  60.0], "label": "Onion"},
    {"features": [ 55, 45,  75,  20.0, 55.0, 6.2,  55.0], "label": "Onion"},
    {"features": [ 65, 35,  85,  24.0, 60.0, 6.8,  65.0], "label": "Onion"},

    # Cauliflower: very high N, cool (12–20°C), high humidity
    {"features": [150, 60, 120,  16.0, 78.0, 6.5,  80.0], "label": "Cauliflower"},
    {"features": [140, 65, 115,  14.0, 75.0, 6.2,  75.0], "label": "Cauliflower"},
    {"features": [160, 55, 125,  18.0, 80.0, 6.8,  85.0], "label": "Cauliflower"},

    # Cabbage: high N, cool, high humidity
    {"features": [120, 60, 100,  15.0, 78.0, 6.5,  75.0], "label": "Cabbage"},
    {"features": [110, 65,  95,  13.0, 75.0, 6.2,  70.0], "label": "Cabbage"},
    {"features": [130, 55, 105,  17.0, 80.0, 6.8,  80.0], "label": "Cabbage"},

    # Brinjal: medium-high N, warm, moderate-high humidity
    {"features": [100, 50,  60,  25.0, 70.0, 6.5, 100.0], "label": "Brinjal"},
    {"features": [ 95, 55,  55,  27.0, 68.0, 6.2,  95.0], "label": "Brinjal"},
    {"features": [105, 45,  65,  23.0, 72.0, 6.8, 105.0], "label": "Brinjal"},

    # Lady Finger: medium-high N, warm, moderate humidity
    {"features": [100, 50,  50,  28.0, 68.0, 6.5,  70.0], "label": "Lady Finger"},
    {"features": [ 95, 55,  45,  30.0, 65.0, 6.2,  65.0], "label": "Lady Finger"},
    {"features": [105, 45,  55,  26.0, 70.0, 6.8,  75.0], "label": "Lady Finger"},

    # Chilli: medium-high N, warm, moderate-high humidity
    {"features": [100, 50,  50,  25.0, 68.0, 6.0, 100.0], "label": "Chilli"},
    {"features": [ 95, 55,  45,  27.0, 65.0, 5.8,  95.0], "label": "Chilli"},
    {"features": [105, 45,  55,  23.0, 70.0, 6.2, 105.0], "label": "Chilli"},

    # Pumpkin: medium N, warm, moderate humidity
    {"features": [ 80, 40,  50,  26.0, 68.0, 6.5,  80.0], "label": "Pumpkin"},
    {"features": [ 75, 45,  45,  28.0, 65.0, 6.2,  75.0], "label": "Pumpkin"},
    {"features": [ 85, 35,  55,  24.0, 70.0, 6.8,  85.0], "label": "Pumpkin"},

    # ── Spices ────────────────────────────────────────────────────────────────
    # Black Pepper: medium N, high K, very humid, high rainfall, acidic
    {"features": [ 60, 45,  90,  26.0, 82.0, 5.8, 200.0], "label": "Black Pepper"},
    {"features": [ 55, 50,  85,  28.0, 85.0, 5.5, 190.0], "label": "Black Pepper"},
    {"features": [ 65, 40,  95,  24.0, 80.0, 6.0, 210.0], "label": "Black Pepper"},

    # Cardamom: medium N, very humid, cool-mild (15–25°C), very acidic, high rain
    {"features": [ 80, 50, 100,  22.0, 88.0, 5.5, 240.0], "label": "Cardamom"},
    {"features": [ 75, 55,  95,  20.0, 90.0, 5.2, 230.0], "label": "Cardamom"},
    {"features": [ 85, 45, 105,  24.0, 85.0, 5.8, 250.0], "label": "Cardamom"},

    # Ginger: medium N, high K, warm-humid, moderate rain, acidic soils
    {"features": [ 80, 50,  80,  25.0, 80.0, 5.5, 150.0], "label": "Ginger"},
    {"features": [ 75, 55,  75,  27.0, 78.0, 5.2, 140.0], "label": "Ginger"},
    {"features": [ 85, 45,  85,  23.0, 82.0, 5.8, 160.0], "label": "Ginger"},

    # Turmeric: medium N, high K, warm-humid, moderate rain, acidic
    {"features": [ 60, 40,  80,  25.0, 78.0, 5.5, 150.0], "label": "Turmeric"},
    {"features": [ 55, 45,  75,  27.0, 75.0, 5.2, 140.0], "label": "Turmeric"},
    {"features": [ 65, 35,  85,  23.0, 80.0, 5.8, 160.0], "label": "Turmeric"},
    {"features": [ 58, 42,  78,  26.0, 77.0, 5.5, 148.0], "label": "Turmeric"},

    # Garlic: medium-high N/K, cool, dry, well-drained loamy
    {"features": [100, 50, 100,  17.0, 55.0, 6.0,  60.0], "label": "Garlic"},
    {"features": [ 95, 55,  95,  15.0, 52.0, 5.8,  55.0], "label": "Garlic"},
    {"features": [105, 45, 105,  19.0, 58.0, 6.2,  65.0], "label": "Garlic"},

    # Coriander: moderate N, cool-warm, low-moderate humidity, well-drained
    {"features": [ 60, 40,  40,  20.0, 58.0, 6.5,  40.0], "label": "Coriander"},
    {"features": [ 55, 45,  35,  22.0, 55.0, 6.2,  35.0], "label": "Coriander"},
    {"features": [ 65, 35,  45,  18.0, 60.0, 6.8,  45.0], "label": "Coriander"},

    # Cumin: low-moderate N, warm-dry, slightly alkaline, very low rain
    {"features": [ 40, 30,  30,  22.0, 48.0, 7.0,  30.0], "label": "Cumin"},
    {"features": [ 35, 35,  25,  24.0, 45.0, 6.8,  25.0], "label": "Cumin"},
    {"features": [ 45, 25,  35,  20.0, 50.0, 7.2,  35.0], "label": "Cumin"},

    # Fenugreek: low-moderate N, cool-warm, low humidity, well-drained
    {"features": [ 40, 30,  30,  20.0, 52.0, 6.5,  40.0], "label": "Fenugreek"},
    {"features": [ 35, 35,  25,  22.0, 48.0, 6.2,  35.0], "label": "Fenugreek"},
    {"features": [ 45, 25,  35,  18.0, 55.0, 6.8,  45.0], "label": "Fenugreek"},
]


# ─────────────────────────────────────────────────────────────────────────────
# Normalization ranges for each feature (used to compute per-feature weight)
# [N, P, K, Temp, Humidity, pH, Rainfall]
# These are the realistic full-range values across all Indian crops
# ─────────────────────────────────────────────────────────────────────────────
# Feature weights: higher = more discriminating for crop differentiation
FEATURE_WEIGHTS = [
    1.0 / 160,   # N:  0-160 kg/ha
    1.0 / 100,   # P:  0-100 kg/ha
    1.0 / 260,   # K:  0-260 kg/ha
    1.0 / 22,    # Temp: 10-32°C → range ≈ 22
    1.0 / 50,    # Humidity: 40-90% → range ≈ 50
    1.0 / 2.8,   # pH: 4.5-7.3 → range ≈ 2.8
    1.0 / 230,   # Rainfall: 25-260 mm → range ≈ 230
]

# Extra importance multipliers — certain features distinguish crops strongly
FEATURE_IMPORTANCE = [1.2, 1.0, 1.2, 1.5, 1.3, 1.8, 1.4]


# ─────────────────────────────────────────────────────────────────────────────
# State -> Canonical Zone mapping so input like "Karnataka" or "karnataka"
# correctly maps to the zone used in CROP_REGIONS
# ─────────────────────────────────────────────────────────────────────────────
STATE_TO_ZONE = {
    # Southern states / Karnataka zone
    "karnataka":         "south",
    "kerala":            "south",
    "tamil nadu":        "south",
    "andhra pradesh":    "south",
    "telangana":         "south",
    "goa":               "south",
    "lakshadweep":       "south",
    "puducherry":        "south",

    # Western states / Gujarat zone
    "gujarat":           "west",
    "maharashtra":       "west",
    "rajasthan":         "west",
    "daman and diu":     "west",
    "dadra and nagar haveli": "west",

    # Northern states / Punjab zone
    "punjab":            "north",
    "haryana":           "north",
    "uttar pradesh":     "north",
    "delhi":             "north",
    "chandigarh":        "north",
    "jammu and kashmir": "north",
    "himachal pradesh":  "north",
    "uttarakhand":       "north",
    "ladakh":            "north",

    # Central states
    "madhya pradesh":    "central",
    "chhattisgarh":      "central",

    # Eastern states / West Bengal zone
    "west bengal":       "east",
    "odisha":            "east",
    "bihar":             "east",
    "jharkhand":         "east",
    "assam":             "northeast",
    "meghalaya":         "northeast",
    "arunachal pradesh": "northeast",
    "manipur":           "northeast",
    "mizoram":           "northeast",
    "nagaland":          "northeast",
    "sikkim":            "northeast",
    "tripura":           "northeast",

    # Union Territories
    "andaman and nicobar islands": "island",
}


# ─────────────────────────────────────────────────────────────────────────────
# CROP_REGIONS: maps crop → list of agro-climatic zones where it thrives
# Zones: "south", "west", "north", "central", "east", "northeast", "island"
# ─────────────────────────────────────────────────────────────────────────────
CROP_ZONES = {
    "Rice":          ["south", "east", "northeast", "north", "central", "island"],
    "Maize":         ["south", "north", "east", "west", "central"],
    "Wheat":         ["north", "west", "central"],
    "Barley":        ["north", "west"],
    "Pearl Millet":  ["north", "west", "central"],
    "Sorghum":       ["west", "south", "central"],
    "Finger Millet": ["south", "west", "east", "northeast"],
    "Oats":          ["north"],
    "Chickpea":      ["north", "west", "central"],
    "Pigeon Pea":    ["west", "south", "east", "central"],
    "Lentil":        ["north", "east", "central"],
    "Green Gram":    ["west", "south", "east", "central"],
    "Black Gram":    ["west", "south", "east"],
    "Kidney Beans":  ["north"],
    "Cotton":        ["west", "north", "south", "central"],
    "Sugarcane":     ["north", "west", "south", "east"],
    "Jute":          ["east", "northeast"],
    "Tobacco":       ["west", "south", "east"],
    "Rubber":        ["south", "northeast"],
    "Groundnuts":    ["west", "south", "east"],
    "Mustard":       ["north", "west", "central"],
    "Soybeans":      ["west", "east", "central"],
    "Sunflower":     ["south", "west", "central"],
    "Sesame":        ["west", "east", "south"],
    "Castor":        ["west", "south"],
    "Safflower":     ["west", "south", "central"],
    "Coffee":        ["south"],
    "Tea":           ["east", "south", "northeast"],
    "Coconut":       ["south", "island"],
    "Cashew":        ["south", "west", "east"],
    "Mango":         ["south", "east", "west", "north", "central"],
    "Banana":        ["south", "east", "west"],
    "Orange":        ["south", "west", "north"],
    "Apple":         ["north"],
    "Grapes":        ["west", "south"],
    "Pomegranate":   ["west", "south"],
    "Papaya":        ["south", "west", "east"],
    "Watermelon":    ["west", "north", "south", "central"],
    "Guava":         ["north", "west", "east"],
    "Pineapple":     ["south", "east", "northeast"],
    "Jackfruit":     ["south", "east", "northeast"],
    "Litchi":        ["north", "east"],
    "Lemon":         ["south", "west"],
    "Potato":        ["north", "east"],
    "Tomato":        ["south", "east", "north", "west"],
    "Onion":         ["west", "south", "north"],
    "Cauliflower":   ["north", "east"],
    "Cabbage":       ["north", "east"],
    "Brinjal":       ["south", "east", "north"],
    "Lady Finger":   ["west", "south", "east"],
    "Chilli":        ["south", "west"],
    "Pumpkin":       ["east", "south", "north"],
    "Black Pepper":  ["south"],
    "Cardamom":      ["south"],
    "Ginger":        ["south", "east", "northeast"],
    "Turmeric":      ["south", "east", "northeast"],
    "Garlic":        ["north", "west", "central"],
    "Coriander":     ["north", "west", "central"],
    "Cumin":         ["west", "north"],
    "Fenugreek":     ["north", "west"],
}


def _get_zone(state_input):
    """Map a state name (any case) to its agro-climatic zone."""
    if not state_input:
        return None
    key = state_input.lower().strip()
    # Direct lookup
    if key in STATE_TO_ZONE:
        return STATE_TO_ZONE[key]
    # Partial match: check if any known state is a substring or supstring
    for state, zone in STATE_TO_ZONE.items():
        if key in state or state in key:
            return zone
    return None


def predict_crops(n, p, k, ph, temp, humidity, rainfall, region=None):
    """
    Predicts best-suited crops using per-feature weighted Euclidean distance.
    - Maps the input state/region to an agro-climatic zone.
    - Filters crops by zone, then ranks by feature similarity.
    - Falls back to all-India if no zone match found.
    Returns top 5 recommendations.
    """
    input_vec = [n, p, k, temp, humidity, ph, rainfall]
    zone = _get_zone(region)

    def _compute_distances(filter_zone):
        distances = []
        for sample in CROP_DATASET:
            label = sample["label"]
            # Zone filter: skip crops not suited to this zone
            if filter_zone and label in CROP_ZONES:
                if filter_zone not in CROP_ZONES[label]:
                    continue
            # Compute weighted Euclidean distance
            sq = 0.0
            for i in range(7):
                diff = (input_vec[i] - sample["features"][i]) * FEATURE_WEIGHTS[i] * FEATURE_IMPORTANCE[i]
                sq += diff * diff
            distances.append((math.sqrt(sq), label))
        return distances

    distances = _compute_distances(zone)
    if not distances:
        # Fallback: no zone filter — use entire India dataset
        distances = _compute_distances(None)

    distances.sort(key=lambda x: x[0])

    # Aggregate: keep best (minimum) distance per crop from top candidates
    seen_labels = set()
    crop_best_dist = {}
    for dist, label in distances:
        if label not in crop_best_dist:
            crop_best_dist[label] = dist
        if len(crop_best_dist) >= 15:
            break

    # Convert distance to a 0-100 match score using exponential decay
    # A distance of 0 = 100%, distance of 0.5 = ~60%, distance of 1.0 = ~37%
    crop_scores = {}
    for label, dist in crop_best_dist.items():
        score = 100.0 * math.exp(-2.0 * dist)
        crop_scores[label] = round(score, 1)

    # Sort descending by score
    sorted_crops = sorted(crop_scores.items(), key=lambda x: x[1], reverse=True)

    # Normalize so the best match is always shown as 98–100%
    if sorted_crops:
        top_score = sorted_crops[0][1]
        if top_score > 0:
            sorted_crops = [
                (c, round(min(100.0, s * 100.0 / top_score), 1))
                for c, s in sorted_crops
            ]

    return [
        {"crop": c, "score": s, "details": get_crop_details(c)}
        for c, s in sorted_crops
        if s >= 20.0
    ][:5]


def get_crop_details(crop_name):
    """Returns soil type, growth duration, and farming tips for each crop."""
    details = {
        "Rice":          {"type": "Kharif Crop", "soil": "Clayey or loamy clay soils that retain water.", "duration": "120-150 days", "tips": "Ensure standing water during early stages. Avoid excess nitrogen."},
        "Maize":         {"type": "Kharif/Rabi Crop", "soil": "Well-drained alluvial soil or red loams.", "duration": "90-110 days", "tips": "Apply high nitrogen fertilizer. Excellent drainage is essential."},
        "Wheat":         {"type": "Rabi Crop", "soil": "Well-drained fertile loamy soils.", "duration": "110-130 days", "tips": "Sow in cool weather. Irrigate at crown root initiation and flowering stages."},
        "Barley":        {"type": "Rabi Cereal Crop", "soil": "Moderately fertile, well-drained loamy soils.", "duration": "100-115 days", "tips": "Higher salinity tolerance than wheat. Keep dry during harvest."},
        "Pearl Millet":  {"type": "Kharif Cereal Crop", "soil": "Sandy loam to loamy soils with good drainage.", "duration": "75-90 days", "tips": "Excellent drought tolerance. Avoids waterlogging. Ideal for low-rainfall areas."},
        "Sorghum":       {"type": "Kharif Cereal Crop", "soil": "Deep, well-drained medium to heavy soils.", "duration": "100-120 days", "tips": "Very drought resistant. Apply nitrogen in splits. Control shoot fly early."},
        "Finger Millet": {"type": "Kharif Cereal Crop", "soil": "Red sandy loam or clay soils, well-drained.", "duration": "100-115 days", "tips": "Rich in calcium. Grows in low-fertility soils. Resistant to blast disease."},
        "Oats":          {"type": "Rabi/Winter Cereal", "soil": "Sandy loam to loam, good moisture retention.", "duration": "90-110 days", "tips": "Ideal for fodder and grain. Requires cool, moist conditions."},
        "Chickpea":      {"type": "Rabi Legume Crop", "soil": "Sandy loam to clay loam, well-drained.", "duration": "90-110 days", "tips": "Fixes nitrogen. Sensitive to waterlogging. Grow in dry cool conditions."},
        "Pigeon Pea":    {"type": "Kharif Legume Crop", "soil": "Well-drained medium to heavy black cotton soils.", "duration": "150-180 days", "tips": "Deep rooted. Intercrop with sorghum. High protein content in grains."},
        "Lentil":        {"type": "Rabi Legume Crop", "soil": "Loamy or clayey loam, well-drained.", "duration": "100-120 days", "tips": "Cold tolerant. Inoculate seeds with Rhizobium. Avoid excess moisture."},
        "Green Gram":    {"type": "Kharif Legume Crop", "soil": "Sandy loam to loam, well-drained.", "duration": "60-75 days", "tips": "Short duration crop. Good for rotation. Very sensitive to waterlogging."},
        "Black Gram":    {"type": "Kharif Legume Crop", "soil": "Loamy to clay loam, moderately drained.", "duration": "65-80 days", "tips": "More moisture tolerant than green gram. Avoid very acidic soils."},
        "Kidney Beans":  {"type": "Rabi Legume Crop", "soil": "Sandy loam to loam, well-drained.", "duration": "90-120 days", "tips": "Prefers cool temperatures in hills. Stake tall varieties for support."},
        "Cotton":        {"type": "Kharif Cash Crop", "soil": "Deep black soil (regur) or alluvial soils.", "duration": "150-180 days", "tips": "Needs plenty of sunshine during harvest. Monitor for sucking pests."},
        "Sugarcane":     {"type": "Cash Crop (Perennial)", "soil": "Deep rich loamy or clayey soils.", "duration": "10-12 months", "tips": "Requires heavy water and manure. Keep weeds clear in first 4 months."},
        "Jute":          {"type": "Fibre Crop (Kharif)", "soil": "New alluvial soils in river basins.", "duration": "120-140 days", "tips": "Harvest at early flowering for high-quality fibre. Retting needs clean water."},
        "Tobacco":       {"type": "Cash Crop", "soil": "Sandy loam to clay loam soils.", "duration": "120-130 days", "tips": "Careful nitrogen management. Desuckering and topping are critical for leaf quality."},
        "Rubber":        {"type": "Plantation Crop (Perennial)", "soil": "Deep, well-drained, acidic laterite loam soils.", "duration": "Perennial (Tapping starts year 5-7)", "tips": "Thrives in high rainfall humid climate. Tap bark carefully at 45-degree angle."},
        "Groundnuts":    {"type": "Kharif Oilseed Crop", "soil": "Sandy loam or loamy soils, loose texture.", "duration": "110-130 days", "tips": "Apply gypsum at pegging stage for pod development and shell strength."},
        "Mustard":       {"type": "Rabi Oilseed Crop", "soil": "Sandy loam to clay loam soils.", "duration": "110-120 days", "tips": "Grows best in cool temperatures. Watch for aphids during flowering."},
        "Soybeans":      {"type": "Kharif Legume/Oilseed", "soil": "Fertile loam or clay loam soils.", "duration": "100-120 days", "tips": "Fixes nitrogen. Protect from moisture stress during pod filling."},
        "Sunflower":     {"type": "Kharif/Rabi Oilseed", "soil": "Well-drained loamy to clay loam soils.", "duration": "90-110 days", "tips": "Phototropic crop. Apply boron micronutrient for better seed setting."},
        "Sesame":        {"type": "Kharif Oilseed Crop", "soil": "Sandy loam to loam, well-drained.", "duration": "85-100 days", "tips": "Very drought tolerant. Avoid waterlogging. One of India's oldest oil crops."},
        "Castor":        {"type": "Kharif Oilseed Crop", "soil": "Well-drained, deep loamy soils.", "duration": "150-180 days", "tips": "Thrives in warm dry conditions. Industrial crop — not for direct food use."},
        "Safflower":     {"type": "Rabi Oilseed Crop", "soil": "Deep, well-drained black or clay loam soils.", "duration": "120-130 days", "tips": "Drought tolerant after establishment. Potassium improves oil content."},
        "Coffee":        {"type": "Plantation Crop (Shade Grown)", "soil": "Rich organic, acidic loamy soil (pH 5.5-6.5).", "duration": "Perennial", "tips": "Needs shade trees. Hand-pick only fully ripe red cherries for best quality."},
        "Tea":           {"type": "Plantation Beverage Crop", "soil": "Deep, acidic loamy soils rich in organic matter (pH 4.5-5.5).", "duration": "Perennial", "tips": "Warm, humid hill slopes. Regular pruning stimulates tender leaf growth."},
        "Coconut":       {"type": "Coastal Plantation Crop", "soil": "Sandy or loamy soils, salt-tolerant.", "duration": "Perennial (Produces year-round)", "tips": "Apply NaCl and organic manure for nut size. Water regularly in dry periods."},
        "Cashew":        {"type": "Horticultural Plantation Crop", "soil": "Sandy loam, laterite or red soils, slightly acidic.", "duration": "Perennial (Harvest Feb-May)", "tips": "Drought tolerant. Avoid heavy clay soils. Prune suckers regularly."},
        "Mango":         {"type": "Horticultural Fruit Crop", "soil": "Deep loamy or alluvial soils with good drainage.", "duration": "Perennial (Harvest in summer)", "tips": "Water young trees regularly. Protect from powdery mildew during flowering."},
        "Banana":        {"type": "Tropical Fruit Crop", "soil": "Rich, moisture-retaining alluvial or volcanic soil.", "duration": "10-12 months", "tips": "High potassium demand. Windbreaks prevent leaf shredding in high winds."},
        "Orange":        {"type": "Citrus Fruit Crop", "soil": "Sandy loam or alluvial soils, pH 6.0-7.0.", "duration": "Perennial (Harvest winter)", "tips": "Periodic zinc and iron micronutrient sprays. Keep root zone weed-free."},
        "Apple":         {"type": "Temperate Fruit Crop", "soil": "Well-drained, deep sandy loam soils.", "duration": "Perennial (Harvest late summer)", "tips": "Needs chilling hours in winter. Prune regularly for balanced growth."},
        "Grapes":        {"type": "Horticultural Vine Crop", "soil": "Well-drained gravelly or sandy loam soils.", "duration": "Perennial (Harvest winter/spring)", "tips": "Provide trellis support. Low humidity canopy prevents downy mildew."},
        "Pomegranate":   {"type": "Arid Fruit Crop", "soil": "Well-drained sandy loam or deep alluvial soils.", "duration": "Perennial (Harvest 150 days after bloom)", "tips": "High drought tolerance. Watch for bacterial blight on fruit rind."},
        "Papaya":        {"type": "Tropical Fruit Crop", "soil": "Sandy loam, rich, deep, well-drained soils.", "duration": "9-11 months", "tips": "Very sensitive to waterlogging. Apply organic nitrogen regularly."},
        "Watermelon":    {"type": "Summer Fruit Crop", "soil": "Sandy or sandy loam soils on river beds.", "duration": "85-100 days", "tips": "Warm, dry weather and full sun. Reduce watering near maturity for sweetness."},
        "Guava":         {"type": "Tropical Fruit Crop", "soil": "Well-drained loam, sand, or clay soils.", "duration": "Perennial (2 harvests/year)", "tips": "Very hardy and adaptable. Potassium and phosphorus improve fruit size."},
        "Pineapple":     {"type": "Tropical Fruit Crop", "soil": "Sandy loam to clayey loam, well-drained, slightly acidic.", "duration": "18-24 months (first crop)", "tips": "Raised beds with mulch. High potassium demand for quality fruits."},
        "Jackfruit":     {"type": "Tropical Tree Fruit", "soil": "Deep loamy or alluvial soils, moist but well-drained.", "duration": "Perennial (Harvest summer)", "tips": "Minimal inputs needed. Bears fruit 3-4 years after planting."},
        "Litchi":        {"type": "Sub-tropical Fruit Crop", "soil": "Deep, well-drained sandy loam, slightly acidic.", "duration": "Perennial (Harvest May-June)", "tips": "Cool dry winters trigger flowering. Apply potassium before fruiting."},
        "Lemon":         {"type": "Citrus Fruit Crop", "soil": "Well-drained sandy loam soils, pH 5.5-7.0.", "duration": "Perennial (Bears year-round)", "tips": "Apply organic mulch. Prune suckers below graft union. Monitor citrus canker."},
        "Potato":        {"type": "Rabi Vegetable Crop", "soil": "Loose, well-aerated sandy loam, slightly acidic.", "duration": "80-100 days", "tips": "Earth up soil to prevent greening. Keep potassium levels high."},
        "Tomato":        {"type": "Kharif/Rabi Vegetable", "soil": "Well-drained sandy loam or clay loam soils.", "duration": "110-120 days", "tips": "Stake plants. High potassium demand for quality. Monitor for blight diseases."},
        "Onion":         {"type": "Rabi Vegetable Crop", "soil": "Well-drained alluvial or sandy loam soils.", "duration": "120-140 days", "tips": "Shallow irrigation. Stop watering 15 days before harvest to improve shelf-life."},
        "Cauliflower":   {"type": "Rabi Vegetable Crop", "soil": "Loamy to clay loam soils with high organic matter.", "duration": "80-120 days", "tips": "Tie leaves over developing curd to prevent browning. High nitrogen demand."},
        "Cabbage":       {"type": "Rabi Vegetable Crop", "soil": "Well-drained loamy or clay loam soils.", "duration": "80-110 days", "tips": "Consistent moisture. Apply calcium to prevent tipburn. Control diamondback moth."},
        "Brinjal":       {"type": "Kharif/Rabi Vegetable", "soil": "Well-drained loamy or sandy loam soils.", "duration": "100-130 days", "tips": "Highly versatile. Apply neem oil sprays against fruit and shoot borer."},
        "Lady Finger":   {"type": "Kharif Vegetable Crop", "soil": "Sandy loam to loam soils, well-drained.", "duration": "50-60 days", "tips": "Harvest pods every 2-3 days to maintain yield. Sensitive to waterlogging."},
        "Chilli":        {"type": "Kharif/Rabi Spice-Vegetable", "soil": "Sandy loam to clay loam, well-drained.", "duration": "120-150 days", "tips": "Potassium improves fruit color and pungency. Monitor for thrips and mites."},
        "Pumpkin":       {"type": "Kharif Vegetable Crop", "soil": "Sandy loam to loamy soils, moist and well-drained.", "duration": "90-120 days", "tips": "Give spreading space. Hand pollinate if natural pollinators are scarce."},
        "Black Pepper":  {"type": "Spice Vine Crop", "soil": "Red loamy or laterite soils rich in humus.", "duration": "Perennial", "tips": "Requires vertical support structures and light shade. Watch for quick wilt disease."},
        "Cardamom":      {"type": "Spice Crop (Shade Loving)", "soil": "Forest loamy soils rich in organic matter.", "duration": "Perennial", "tips": "Grow under tall shade trees. Maintain high humidity and moist soil year-round."},
        "Ginger":        {"type": "Kharif Spice Crop", "soil": "Well-drained, loamy to clayey loam with high organic matter.", "duration": "8-9 months", "tips": "Mulch heavily. Avoid standing water. Earthing promotes rhizome development."},
        "Turmeric":      {"type": "Kharif Spice Crop", "soil": "Well-drained loamy or clayey loam, high organic matter.", "duration": "8-9 months", "tips": "Heavy organic manure. Monthly earthing promotes good rhizome yield."},
        "Garlic":        {"type": "Rabi Spice Crop", "soil": "Well-drained sandy loam or loamy soils.", "duration": "130-180 days", "tips": "Avoid heavy clay soils. Phosphorus and potassium improve bulb development."},
        "Coriander":     {"type": "Rabi Spice Crop", "soil": "Sandy loam to loam soils, well-drained.", "duration": "90-110 days", "tips": "Dual purpose: leaves and seeds. Keep soil moist during germination."},
        "Cumin":         {"type": "Rabi Spice Crop", "soil": "Sandy loam to loam soils, slightly alkaline.", "duration": "100-110 days", "tips": "Extremely drought tolerant. Dry cool conditions are ideal. Watch for wilt disease."},
        "Fenugreek":     {"type": "Rabi Spice/Fodder Crop", "soil": "Sandy loam to clay loam soils, well-drained.", "duration": "90-100 days", "tips": "Multi-purpose: leaves, seeds, and fodder. Fixes nitrogen. Grows in mild winters."},
    }
    return details.get(crop_name, {
        "type": "General Crop",
        "soil": "Standard agricultural soil.",
        "duration": "Varies",
        "tips": "Consult local agricultural extension office for region-specific advice."
    })
