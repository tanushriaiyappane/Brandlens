"""
ESTIMATED benchmark reference set.
NOT extracted. Figures approximated from public brand scale and typical
engagement patterns for the tier. Rendered with a visible 'estimated' label.
"""

BENCHMARK = [
# ---------- SPORTSWEAR (Nike's real peer set) ----------
("adidas", "adidas", "sportswear", 28900000, 1180, 4200,
 "adidas | Impossible Is Nothing", "adidas.com", [
  (34000, 210, "y", 3, "n", "Football boot launch campaign", "adidas,impossibleisnothing"),
  (52000, 340, "y", 8, "n", "Athlete signature drop", "adidas,originals"),
  (21000, 130, "n", 14, "n", "Originals lifestyle carousel", "adidasoriginals"),
  (67000, 410, "y", 19, "n", "Running collection reveal", "adidasrunning"),
  (29000, 180, "y", 26, "n", "Sustainability campaign", "adidas,endplasticwaste")]),

("puma", "PUMA", "sportswear", 14200000, 890, 3800,
 "PUMA | Forever. Faster.", "puma.com", [
  (18000, 95, "y", 2, "n", "Speedcat retro relaunch", "puma,speedcat"),
  (24000, 140, "y", 9, "n", "Motorsport collection", "puma,motorsport"),
  (11000, 62, "n", 15, "n", "Athlete campaign carousel", "puma,foreverfaster"),
  (31000, 190, "y", 22, "n", "Football kit reveal", "puma,football"),
  (9800, 55, "y", 30, "n", "Training range launch", "puma,training")]),

("skechers", "Skechers", "sportswear", 2100000, 420, 5100,
 "Skechers | Comfort Technology Company", "skechers.com", [
  (3400, 41, "y", 4, "n", "Slip-ins hands free launch", "skechers,slipins"),
  (2800, 28, "n", 11, "n", "Walking shoe comfort feature", "skechers,comfort"),
  (5100, 67, "y", 18, "n", "Celebrity collab announcement", "skechers"),
  (2200, 19, "n", 25, "n", "Kids collection carousel", "skecherskids"),
  (4300, 52, "y", 33, "n", "Arch fit technology explainer", "skechers,archfit")]),

("one8", "One8 by Virat Kohli", "sportswear", 312000, 34, 890,
 "One8 | By Virat Kohli | Performance meets style", "one8.com", [
  (8900, 120, "y", 5, "n", "New drop with Virat", "one8,viratkohli"),
  (4200, 68, "n", 12, "n", "Training essentials carousel", "one8,fitness"),
  (12400, 210, "y", 20, "n", "Campaign film behind the scenes", "one8,viratkohli"),
  (3100, 44, "n", 28, "n", "Footwear collection feature", "one8,sneakers"),
  (6700, 91, "y", 36, "n", "Athlete lifestyle reel", "one8,performance")]),

("walkaroo_india", "Walkaroo", "sportswear", 118000, 12, 640,
 "Walkaroo | Footwear for every step | Made in India", None, [
  (1100, 14, "y", 6, "n", "Monsoon collection launch", "walkaroo,footwear"),
  (620, 8, "n", 16, "n", "Sports shoe range carousel", "walkaroo,sports"),
  (1900, 27, "y", 24, "n", "Festive offer campaign", "walkaroo,festivesale"),
  (480, 5, "n", 35, "n", "Store locator announcement", "walkaroo"),
  (1400, 19, "y", 44, "n", "Comfort range feature", "walkaroo,comfort")]),

("campusshoes", "Campus Activewear", "sportswear", 486000, 88, 1750,
 "Campus | India's sports footwear brand", "campusshoes.com", [
  (5200, 61, "y", 3, "n", "New running silhouette drop", "campus,running"),
  (2900, 33, "n", 10, "n", "Campus x athlete carousel", "campusshoes"),
  (7800, 104, "y", 17, "n", "Festive campaign film", "campus,festive"),
  (2100, 24, "n", 27, "n", "Sneaker styling guide", "campus,sneakers"),
  (4600, 55, "y", 34, "n", "Gym collection reel", "campus,activewear")]),

# ---------- BEVERAGE (Kinley's real peer set) ----------
("bisleri", "Bisleri", "beverage", 148000, 22, 1100,
 "Bisleri | India's most trusted water", "bisleri.com", [
  (2400, 31, "y", 4, "n", "Purity process explainer", "bisleri,purewater"),
  (1800, 22, "n", 12, "n", "Summer hydration carousel", "bisleri,hydration"),
  (5600, 78, "y", 19, "n", "Brand film campaign", "bisleri"),
  (1200, 14, "n", 28, "n", "Sustainability bottle recycling", "bisleri,recycle"),
  (3100, 41, "y", 37, "n", "Festival hydration reel", "bisleri")]),

("aquafinaindia", "Aquafina India", "beverage", 62000, 9, 480,
 "Aquafina | Pure Hydration", None, [
  (890, 11, "y", 7, "n", "Fashion week partnership", "aquafina,purity"),
  (540, 6, "n", 18, "n", "Hydration reminder carousel", "aquafina"),
  (1600, 24, "y", 26, "n", "Summer campaign film", "aquafina,summer"),
  (410, 4, "n", 35, "n", "Product range feature", "aquafina"),
  (1100, 16, "y", 43, "n", "Athlete hydration collab", "aquafina,sports")]),

("reddotdrinks", "Paper Boat", "beverage", 214000, 41, 1420,
 "Paper Boat | Drinks and Memories", "paperboatdrinks.com", [
  (6800, 92, "y", 5, "n", "Nostalgia campaign film", "paperboat,memories"),
  (3200, 44, "n", 13, "n", "New flavour launch carousel", "paperboat"),
  (9400, 138, "y", 21, "n", "Childhood memory storytelling", "paperboat,nostalgia"),
  (2600, 31, "n", 30, "n", "Festive gifting pack", "paperboat,festive"),
  (5100, 68, "y", 39, "n", "Regional flavour reel", "paperboat,india")]),

# ---------- BEAUTY (extra peers for Sephora / Rare Beauty) ----------
("nykaabeauty", "Nykaa Beauty", "beauty", 2400000, 310, 6800,
 "Nykaa | Your Beauty, Our Passion", "nykaa.com", [
  (4100, 58, "y", 2, "n", "Festive makeup tutorial", "nykaa,makeup"),
  (2700, 34, "n", 7, "n", "Product launch carousel", "nykaabeauty"),
  (8900, 121, "y", 14, "n", "Creator collab GRWM", "nykaa,grwm"),
  (1900, 21, "n", 23, "n", "Skincare routine guide", "nykaa,skincare"),
  (5400, 74, "y", 31, "n", "Sale announcement reel", "nykaa,pinksale")]),

("mamaearth.in", "Mamaearth", "beauty", 1100000, 190, 4300,
 "Mamaearth | Goodness Inside | Toxin-free beauty", "mamaearth.in", [
  (2900, 38, "y", 4, "n", "Onion hair oil demo", "mamaearth,haircare"),
  (1700, 19, "n", 11, "n", "Ingredient transparency carousel", "mamaearth,natural"),
  (6200, 84, "y", 18, "n", "Customer transformation story", "mamaearth"),
  (1300, 15, "n", 27, "n", "New launch feature", "mamaearth,skincare"),
  (3800, 49, "y", 35, "n", "Sustainability plantgoodness", "mamaearth,plantgoodness")]),

# ---------- FOOD (extra peers) ----------
("swiggyindia", "Swiggy", "food", 1900000, 260, 5600,
 "Swiggy | Anything, Anytime, Anywhere", "swiggy.com", [
  (12000, 340, "y", 1, "n", "Meme marketing reel", "swiggy,foodie"),
  (7400, 190, "n", 4, "n", "Trending food carousel", "swiggy"),
  (21000, 520, "y", 9, "n", "Viral campaign moment", "swiggy,swiggyit"),
  (5900, 140, "n", 16, "n", "Restaurant partner spotlight", "swiggy"),
  (14000, 380, "y", 22, "n", "Festive delivery reel", "swiggy,festive")]),

("zomato", "Zomato", "food", 2300000, 180, 4900,
 "Zomato | Better food for more people", "zomato.com", [
  (18000, 460, "y", 2, "n", "Signature meme post", "zomato"),
  (9200, 240, "n", 6, "n", "Food trend carousel", "zomato,foodie"),
  (27000, 690, "y", 12, "n", "Viral brand moment", "zomato"),
  (6800, 170, "n", 19, "n", "Restaurant feature", "zomato"),
  (16000, 410, "y", 27, "n", "Late night cravings reel", "zomato,latenight")]),

# ---------- APPAREL (extra peers) ----------
("hm", "H&M", "apparel", 39000000, 420, 7200,
 "H&M | Fashion and quality at the best price", "hm.com", [
  (14000, 88, "y", 3, "n", "Seasonal collection film", "hm,fashion"),
  (9200, 51, "n", 9, "n", "Style edit carousel", "hm,style"),
  (22000, 140, "y", 16, "n", "Designer collab reveal", "hm,collab"),
  (7100, 39, "n", 24, "n", "Conscious collection", "hm,sustainable"),
  (16000, 97, "y", 32, "n", "Campaign behind the scenes", "hm")]),

("fabindiaofficial", "Fabindia", "apparel", 680000, 74, 3100,
 "Fabindia | Celebrating India's craft heritage", "fabindia.com", [
  (4800, 62, "n", 5, "n", "Handloom collection carousel", "fabindia,handloom"),
  (2900, 34, "y", 13, "n", "Artisan story reel", "fabindia,craft"),
  (7600, 98, "y", 20, "n", "Festive collection launch", "fabindia,festive"),
  (2100, 24, "n", 29, "n", "Home decor range", "fabindia,home"),
  (5300, 71, "y", 38, "n", "Sustainable fashion film", "fabindia")]),
]