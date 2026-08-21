"""
BrandLens seed corpus - 15 real Instagram business profiles.
Format per profile:
  (username, display_name, category, followers, following, media_count, bio, link, posts)
Each post: (likes, comments, is_reel, days_ago, location_tagged, caption_gist, hashtags_csv)
"""

SEED = [
# ============ EDUCATION (demo category - 4 profiles) ============
("saveethaclg", "Saveetha Institute of Medical and Science", "education", 216, 12, 5,
 "Saveetha Institute of Medical and Science | Classic shots of Saveetha | If you're a Saveethavian just follow up",
 None, [
  (50, 0, "n", 1134, "n", "SCAD Saveetha College of Architecture and Design building",
   "saveetha,saveethauniversity,saveethaengineeringcollege,saveethamedicalcollege,saveethamemes"),
  (37, 0, "n", 1134, "n", "AHS Building Saveetha College of Physiotherapy",
   "saveetha,saveethauniversity,saveethamedicalcollege,saveethacollegeofoccupationaltherapy"),
  (46, 0, "n", 1141, "n", "Saveetha University aerial campus view",
   "saveethamedicalcollege,saveethamemes,saveetha,saveethauniversity,saveethaengineeringcollege"),
  (43, 0, "n", 1141, "n", "Saveetha College of Physiotherapy campus building",
   "saveethamedicalcollege,saveethamemes,saveetha,saveethauniversity"),
  (41, 0, "n", 1141, "n", "Saveetha Engineering College campus building",
   "saveethamedicalcollege,saveethamemes,saveethaengineeringcollege,saveetha,saveethauniversity"),
 ]),

("ktr_campus", "SRM University - SRMIST", "education", 44800, 15, 704,
 "SRM University - SRMIST | KTR - RMP - VDP - TRP - AP | Academic Updates | Campus Life & Events | Placements & Student Success",
 None, [
  (1642, 0, "n", 1, "n", "Onam Celebration 2026 Daddy is Coming Da teaser",
   "SRMKTR,Onam2026,DaddyIsComingDa,OnamCelebration,ComingSoon"),
  (3071, 0, "y", 1, "n", "SRM Paarivendhar Pongal Celebration 2026",
   "srmuniversity,srmpongal,paarivendhar"),
  (3981, 3, "y", 1, "n", "Thalapathy Kacheri at Robo Fest SRM KTR",
   "srmkattankulathur,srmktr,srmuniversity,srmcollege"),
  (1603, 0, "n", 1, "n", "Nayanthara and Kavin visit SRM Trichy campus",
   "srmtrichy,srmuniversity,nayanthara,kavin,srmtrp"),
  (0, 2, "y", 1, "n", "Kavin and Nayanthara star-studded welcome SRM Trichy collab",
   "srmist,srmuniversity,trendingreels,kavin,nayantharaa"),
 ]),

("smvec_official", "Sri Manakula Vinayagar Engineering College", "education", 17200, 3, 699,
 "Sri Manakula Vinayagar Engineering College | Innovating Minds, Building Futures | 4-star rating from IIC-MHRD | 90% placement for students | No.1 Engineering College in Puducherry",
 None, [
  (56, 0, "n", 140, "n", "Engineering Era admissions 2026-27 legacy NAAC A grade", ""),
  (106, 0, "n", 140, "n", "Engineering student car project admissions campaign", ""),
  (58, 2, "n", 140, "n", "Admissions open 2026-27 signup illustration", ""),
  (1384, 0, "y", 1, "n", "Once More movie team campus visit Arun Das",
   "OnceMore,OnceMoreAtSMVEC,SMVEC,MovieTeam,CampusEvent"),
  (1766, 0, "n", 1, "n", "Once More movie team campus visit carousel Arun Das",
   "OnceMore,OnceMoreAtSMVEC,SMVEC,MovieTeam,CampusEvent"),
 ]),

("iitmadrasofficial", "IIT Madras", "education", 115000, 28, 4829,
 "IIT Madras | Welcome to the official Instagram page of Indian Institute of Technology Madras (IITM). | Sardar Patel Road, Guindy, Chennai, India 600036",
 None, [
  (1682, 0, "n", 64, "n", "QS World University Rankings 2027 rank 170 announcement", ""),
  (1894, 0, "y", 351, "n", "NIRF India Rankings 2025 number 1 engineering overall", ""),
  (1276, 0, "y", 455, "n", "Operation Sindoor message from Director Prof V Kamakoti",
   "OperationSindoor,IITMadras,ViksitBharat2047"),
  (94, 0, "n", 1, "n", "MC2+ Ignite energy accelerator launch with MoPNG", ""),
  (149, 0, "n", 1, "n", "CoE Winter School 2026 conference registration announcement", ""),
 ]),

# ============ APPAREL / RETAIL (4 profiles) ============
("anukriti.studio", "Anukriti Studio", "apparel", 18600, 35, 888,
 "Anukriti Studio | Kurti sets & Salwars | Premium Handpicked Indian wear | WhatsApp: 7019553162 | Video calling available on appointment | Email: anukritistudio@gmail.com",
 "wa.me/7019553162", [
  (574, 1, "y", 301, "y", "Latest collection launch photoshoot reveal",
   "AnukritiStudio,NewCollection,FestiveEdit,FashionReel,BehindTheShoot,StyleWithAnukriti,IndianWear,BangaloreFashion"),
  (2, 0, "y", 1, "n", "Co-Ord set flat 20 percent off sale",
   "AnukritiStudio,Flat20Off,CoOrdSets,SaleAlert,NewArrivals"),
  (9, 2, "y", 1, "n", "Mul Chanderi collection new arrivals",
   "NewArrivals,MulChanderi,AnukritiStudio,EthnicWear,ElegantStyle"),
  (6, 0, "y", 1, "n", "Pure Mul Cotton dress flat 20 percent off",
   "AnukritiStudio,Flat20Off,MulCotton,CottonDress,NewArrival"),
 ]),

("silver_lady.in", "Silver Lady", "apparel", 419000, 74, 6032,
 "Silver_lady | By @dr.anishma.j | Adyar, VR Chennai, Velachery, RS Puram CBE, Langval mall, Palarivattom | WHATSAPP 9995275036 | UNBOXING VIDEO MUST | NO RETURN/EXCHANGE",
 None, [
  (26500, 3, "y", 455, "n", "Silver Lady boutique shopping VR Chennai collab",
   "shopping,salwarsuitsforwomen,kurti,ethnicindianwear,sarees,customisationavailable,chennai,vrchennai,silverladyboutique,collab"),
  (1569, 4, "y", 406, "y", "RS Puram Coimbatore store grand opening", ""),
  (12700, 0, "y", 318, "y", "Designer boutique Diwali collection VR Mall collab", ""),
  (84, 0, "y", 1, "y", "5000 rupee SILVERLADY budget shopping challenge", ""),
  (333, 2, "y", 7, "n", "Velachery shop haul with friend",
   "tamilvlogs,schoolfriends,funwithfriends"),
 ]),

("thelegendsaravanastores", "The Legend Saravana Stores", "apparel", 484000, 3, 1604,
 "The Legend Saravana Stores | Bramandamana experience awaits for you! | Locations: Padi | T.Nagar",
 None, [
  (28700, 4, "y", 28, "n", "Aadi Sale massive offers T Nagar Padi",
   "TheLegendSaravanaStores,AadiSale,1Plus1Offer,SaleAlert"),
  (278, 1, "y", 1, "n", "Aadi shopping with Machaan campaign",
   "TheLegendSaravanaStores,AadiShopping,AadiOffers,Machaan,AadiShoppingWithMachaan"),
  (77, 1, "y", 2, "n", "Varalakshmi Vratham blouse collection",
   "TheLegendSaravanaStores,VaralakshmiVratham,BlouseCollection,FestiveCollection,TraditionalWear"),
  (149, 0, "y", 4, "n", "Varalakshmi Silver Pooja Set collection",
   "TheLegendSaravanaStores,VaralakshmiVratham,VaralakshmiPooja,SilverCollection"),
  (109, 0, "y", 9, "n", "Thaai Maaman Seer jewellery tradition collab",
   "TheLegendSaravanaStores,ThaaiMaamanSeer,JewelleryCollections,AadiOfferSale"),
 ]),

("myzudio", "Zudio", "apparel", 1200000, 2, 962,
 "Zudio | The Official Page of What's In | For all things beauty @myzudiobeauty",
 None, [
  (999, 3, "n", 1, "n", "Onam edit collection in stores tomorrow", "myzudio"),
  (803, 3, "y", 2, "n", "Zudio sale haul winners announcement", "zudiosalehaul,myzudio"),
  (2110, 4, "y", 1, "n", "New in not for long store showcase", "myzudio"),
  (406, 4, "y", 1, "n", "Freedom looks better with a deal 299 or less", "myzudio"),
  (6559, 3, "y", 1, "n", "POV 299 or less wardrobe unlock sale", "myzudio"),
 ]),

# ============ FOOD / BEVERAGE (4 profiles) ============
("annesbakes.py", "Anne's Bakes Py", "food", 801, 1378, 178,
 "Anne's Bakes Py | Pondicherry | Customized Cakes and Brownies | Dessert tubs | Homebaker | FSSAI registered",
 None, [
  (0, 0, "y", 189, "n", "Valentine's Day combo offer collab",
   "vjrajibrindha,valentinesday,offers,annesbakes,homemadecakes"),
  (6, 0, "n", 238, "n", "Christmas season plum cakes closing date",
   "bestcakesinpy,plumcakes,teacake,brownies,christmascakes"),
  (2, 0, "y", 273, "n", "Christmas plum cakes launch egg and eggless options",
   "pondicherrybakes,pondicherrybestplumcakes,yulelogcake,teacake,fruitplum,rumplum"),
  (128, 0, "n", 146, "n", "Baker introduction Vishnupriya Pondicherry home baker",
   "HomeBaker,WomenWhoBake,PondicherryEats,BakersOfInstagram,BakingLove,EntrepreneurLife,HandmadeWithLove,SmallBizSupport"),
  (9, 0, "n", 190, "n", "Valentine's Day special hampers pricing",
   "trendingvalentinesdaycombo,pondicherry,valentinesday,lovemonth"),
 ]),

("cookdtv", "Cookd", "food", 2100000, 23, 4103,
 "Cookd | Kitchen/cooking | The only All-in-1 Masalas | @lifeatcookd",
 None, [
  (776, 4, "y", 1, "n", "Rava Kesari one tumbler easy recipe method", "Cookd,ravakesari"),
  (3409, 4, "y", 1, "n", "Onam Kumbilappam Kerala favourite POV", "Cookd,kumbilappam"),
  (1133, 3, "y", 1, "n", "Non-stick pan hack Sappa Matter Bro", "sappamatterbro"),
  (9276, 4, "y", 5, "n", "Kongunadu special Vetrilai Poondu Sadham recipe", "kongunadu,Cookd"),
  (1394, 4, "y", 1, "n", "Peerkangai skin chutney recipe reveal",
   "peerkangaitholchutney,cookd,cooking"),
 ]),

("zaitoonindia", "Zaitoon Restaurant", "food", 8257, 1, 263,
 "Zaitoon Restaurant | Authentic Arabic Delicacies, With unmatched flavours! | Adajan & Lajpore | Surat",
 None, [
  (46, 0, "n", 455, "n", "Zaitoon culinary heritage tradition brand story",
   "SoulfulCooking,CulinaryHeritage,FoodWithAStory,AuthenticFlavors,FoodieJourney,SlowCookedLove,DineDifferently"),
  (12, 0, "n", 1, "n", "Zaitoon Food Resort ambience dine and unwind", ""),
  (11, 0, "n", 2, "n", "Deep flavours tender bites mutton curry dish feature", ""),
  (75, 0, "n", 455, "n", "Biggest platter announcement visit today",
   "zaitoon,restuarant,platter"),
  (433, 4, "n", 455, "n", "Collaboration with Chef Kadar Khan launch",
   "ZaitoonXChefKadarKhan,FlavorsWithLegacy,CulinaryMastery"),
 ]),

("kinleyind", "Kinley India", "beverage", 10800, 1, 47,
 "Kinley India | Hydration at its purest. Trust at its strongest.",
 None, [
  (3671, 0, "y", 42, "n", "Dhoni birthday meet giveaway collab with nofilterabhi",
   "Ad,mahendrasinghdhoni,happybirthdaydhoni,nostalgia,storytelling"),
  (248000, 5, "y", 42, "n", "Why MS Dhoni is more than a cricketer birthday contest collab", ""),
  (83, 3, "y", 42, "n", "Happy Birthday Dhoni trust tribute post",
   "Kinley,msdhoni,HappyBirthdayDhoni,trust"),
  (1224, 4, "y", 21, "n", "Puri Rath Yatra hydration effort collab with thebetterindia", ""),
  (15600, 4, "y", 28, "n", "Odisha growing up story reel collab with prakrutimishra", ""),
 ]),

# ============ GLOBAL BENCHMARKS (3 profiles) ============
("nike", "Nike", "sportswear", 291000000, 263, 1668,
 "Nike | Just Do It. | One Bowerman Dr, Beaverton, Oregon 97005",
 "empli.fi/nike", [
  (71500, 5, "y", 4, "n", "Diana Taurasi number retired Phoenix Mercury tribute", ""),
  (46600, 5, "y", 10, "n", "Ja Morant Ja 4 Nightmare shoe launch", ""),
  (200000, 5, "y", 21, "n", "The game looks different basketball campaign", ""),
  (990000, 0, "n", 22, "n", "Nike Studio Fleece style feature carousel", ""),
  (18100, 4, "y", 29, "n", "Aero-FIT air conditioning for athletes launch", ""),
 ]),

("sephora", "Sephora", "beauty", 22600000, 1066, 8877,
 "Sephora | We Belong to Something Beautiful",
 None, [
  (2644, 5, "y", 5, "n", "Olive Young K-beauty first look teaser", ""),
  (4572, 0, "n", 6, "n", "Olive Young now at Sephora street stunt",
   "OliveYoungKBeautyEdit,OliveYoungXSephora,OliveYoungGlobal"),
  (3646, 3, "y", 4, "n", "Olive Young Korea number 1 beauty store reveal countdown",
   "oliveyoungkbeautyedit,oliveyoungxsephora,oliveyoungglobal"),
  (581, 0, "y", 5, "n", "INNBEAUTY PROJECT Extreme Cleanse mascara test", "SephoraSquad"),
  (1750, 0, "y", 5, "n", "Olive Young just landed from Seoul baggage claim", ""),
 ]),

("rarebeauty", "Rare Beauty by Selena Gomez", "beauty", 8600000, 408, 5077,
 "Rare Beauty by Selena Gomez | Made to feel good in. | @sephora @ultabeauty @spacenk @blushbaroficial",
 None, [
  (421000, 3, "n", 1225, "n", "RareReminder self-acceptance handwritten note", "RareReminder"),
  (5525, 3, "y", 4, "n", "Rare Beginnings Eau de Parfum launch scent campaign", ""),
  (11300, 5, "y", 4, "n", "Soft Pinch Bouncy Blush trio product feature", ""),
  (12400, 5, "n", 3, "n", "Brow Harmony headband giveaway collab", ""),
  (17800, 4, "y", 5, "n", "New beginnings mixed emotions growth reflection", ""),
 ]),
]