import random

travel_data = {

    "Bangkok": [
        {"name": "The Grand Palace", "budget": 500},
        {"name": "Wat Arun (Temple of Dawn)", "budget": 200},
        {"name": "Chatuchak Weekend Market", "budget": 800},
        {"name": "Jim Thompson House", "budget": 400},
        {"name": "Asiatique The Riverfront", "budget": 600}
    ],

    "Samut Prakan": [
        {"name": "Ancient City (Muang Boran)", "budget": 300},
        {"name": "Erawan Museum", "budget": 250},
        {"name": "Bang Nam Phueng Floating Market", "budget": 200},
        {"name": "Bang Pu Seaside", "budget": 150},
        {"name": "Samut Prakan Crocodile Farm & Zoo", "budget": 350}
    ],

    "Nonthaburi": [
        {"name": "Koh Kret (Pottery Village)", "budget": 300},
        {"name": "Wat Chaloem Phra Kiat Phra Non", "budget": 150},
        {"name": "Central Plaza Rattanathibet (shopping)", "budget": 500},
        {"name": "Botanic Garden (Thaio)", "budget": 200},
        {"name": "Wat Chaloem Phra Kiat", "budget": 150}
    ],

    "Pathum Thani": [
        {"name": "Dream World", "budget": 700},
        {"name": "Pathum Thani Floating Market (e.g., Wat Chedi Hoi)",
         "budget": 200},
        {"name": "Wat Phra Dhammakaya", "budget": 100},
        {"name": "Ancient Town (Ayothaya style parks)", "budget": 300},
        {"name": "Thammasat University Rangsit area (cultural)",
         "budget": 150}
    ],

    "Ayutthaya": [
        {"name": "Ayutthaya Historical Park", "budget": 300},
        {"name": "Wat Mahathat", "budget": 150},
        {"name": "Wat Phra Si Sanphet", "budget": 150},
        {"name": "Bang Pa-In Royal Palace", "budget": 250},
        {"name": "Chao Sam Phraya National Museum", "budget": 200}
    ],

    "Ang Thong": [
        {"name": "Wat Muang (Great Buddha)", "budget": 100},
        {"name": "Sala Loi (Water pavilion)", "budget": 150},
        {"name": "Bueng Chawak (lake area)", "budget": 200},
        {"name": "Kao Ngu Stone Park", "budget": 200},
        {"name": "Ang Thong National Museum", "budget": 120}
    ],

    "Lopburi": [
        {"name": "Phra Prang Sam Yot (Monkey Temple)", "budget": 100},
        {"name": "King Narai's Palace", "budget": 120},
        {"name": "Wat Phra Si Rattana Mahathat", "budget": 80},
        {"name": "Barom Racha Kachorn Park", "budget": 100},
        {"name": "Lopburi Zoo", "budget": 150}
    ],

    "Sing Buri": [
        {"name": "In Buri Old Market", "budget": 100},
        {"name": "Bueng Khong Long (local lake)", "budget": 120},
        {"name": "Wat Phlapphla Chai", "budget": 80},
        {"name": "Sing Buri City Pillar Shrine", "budget": 80},
        {"name": "Local riverfront markets", "budget": 150}
    ],

    "Chai Nat": [
        {"name": "Chai Nat Bird Park", "budget": 200},
        {"name": "Wat Phra Non", "budget": 100},
        {"name": "Tha Sung Temple (nearby)", "budget": 120},
        {"name": "Chao Phraya Dam viewpoint", "budget": 80},
        {"name": "Local floating markets", "budget": 150}
    ],

    "Saraburi": [
        {"name": "Wat Phra Phutthabat", "budget": 120},
        {"name": "Sunflower Fields (seasonal)", "budget": 200},
        {"name": "Chet Sao Noi Waterfall", "budget": 150},
        {"name": "Khao Sam Lan National Park", "budget": 200},
        {"name": "Saraburi Railway Station area (heritage)", "budget": 100}
    ],

    "Chonburi": [
        {"name": "Pattaya Beach", "budget": 800},
        {"name": "Koh Larn (Coral Island)", "budget": 1200},
        {"name": "Nong Nooch Tropical Garden", "budget": 700},
        {"name": "Sanctuary of Truth", "budget": 600},
        {"name": "Cartoon Network Amazone Waterpark", "budget": 900}
    ],

    "Rayong": [
        {"name": "Khao Laem Ya - Mu Ko Samet National Park", "budget": 500},
        {"name": "Mae Ram Phueng Beach", "budget": 300},
        {"name": "Laem Mae Phim Beach", "budget": 300},
        {"name": "Koh Samet (island)", "budget": 1200},
        {"name": "Rayong Seafood Markets", "budget": 400}
    ],

    "Chanthaburi": [
        {"name": "Cathedral of the Immaculate Conception", "budget": 100},
        {"name": "Chanthaburi Gem Markets", "budget": 500},
        {"name": "Namtok Phlio National Park", "budget": 250},
        {"name": "Khao Khitchakut National Park", "budget": 300},
        {"name": "Chanthaboon Waterfront Community", "budget": 200}
    ],

    "Trat": [
        {"name": "Koh Chang", "budget": 1500},
        {"name": "Klong Prao Beach", "budget": 800},
        {"name": "Mu Ko Chang National Park", "budget": 500},
        {"name": "Trat Old Town", "budget": 200},
        {"name": "Fishing Villages (Laem Ngop)", "budget": 250}
    ],

    "Chachoengsao": [
        {"name": "Wat Sothon", "budget": 80},
        {"name": "Bang Pakong River Cruise", "budget": 200},
        {"name": "Khlong Suan Market", "budget": 150},
        {"name": "Wat Tai", "budget": 100},
        {"name": "Old Town Cultural Walks", "budget": 120}
    ],

    "Prachinburi": [
        {"name": "Khao Yai National Park (entrance areas)", "budget": 600},
        {"name": "Prasat Sikhoraphum (nearby)", "budget": 200},
        {"name": "Namtok Phlio (local sites)", "budget": 250},
        {"name": "Wat Pho Si", "budget": 100},
        {"name": "Local waterfalls and nature trails", "budget": 200}
    ],

    "Nakhon Nayok": [
        {"name": "Mae Wong National Park (parts)", "budget": 300},
        {"name": "Nakhon Nayok Waterfalls (e.g., Sarika)", "budget": 250},
        {"name": "Bung Boraphet (nearby)", "budget": 200},
        {"name": "Wat Phra Maha Chedi Tripob Trimongkol", "budget": 100},
        {"name": "Adventure activities (rafting, zipline)", "budget": 800}
    ],

    "Sa Kaeo": [
        {"name": "Pha Charoen (viewpoints)", "budget": 200},
        {"name": "Aranyaprathet border markets (for shopping)", "budget": 300},
        {"name": "Khao Ang Rue Nai Wildlife Sanctuary", "budget": 250},
        {"name": "Wat Salawan", "budget": 100},
        {"name": "Local cultural villages", "budget": 150}
    ],

    "Nakhon Ratchasima": [
        {"name": "Khao Yai National Park (main area)", "budget": 800},
        {"name": "Phimai Historical Park", "budget": 300},
        {"name": "Khao Yai vineyards & wineries", "budget": 600},
        {"name": "Nakorn Ratchasima Zoo", "budget": 250},
        {"name": "Dan Khun Thot local markets", "budget": 150}
    ],

    "Buri Ram": [
        {"name": "Phanom Rung Historical Park", "budget": 350},
        {"name": "Khao Kradong Forest Park", "budget": 120},
        {"name": "I-Mobile Stadium area (events)", "budget": 200},
        {"name": "Si Thep Historical Park (nearby)", "budget": 300},
        {"name": "Local food markets", "budget": 150}
    ],

    "Surin": [
        {"name": "Surin Elephant Round-up (annual)", "budget": 800},
        {"name": "Prasat Sikhoraphum", "budget": 200},
        {"name": "Surin National Museum", "budget": 150},
        {"name": "Khmer ruins and temples", "budget": 200},
        {"name": "Local silk-weaving villages", "budget": 200}
    ],

    "Si Sa Ket": [
        {"name": "Prasat Hin Phanom Rung (nearby)", "budget": 300},
        {"name": "Si Sa Ket National Museum", "budget": 150},
        {"name": "Khmer ruins at Prasat Ban Phluang", "budget": 200},
        {"name": "Wat Phra That", "budget": 100},
        {"name": "Local markets and festivals", "budget": 150}
    ],

    "Ubon Ratchathani": [
        {"name": "Pha Taem National Park", "budget": 400},
        {"name": "Wat Nong Bua", "budget": 100},
        {"name": "Ubon Ratchathani Candle Festival (seasonal)",
         "budget": 300},
        {"name": "Thung Si Mueang Park", "budget": 80},
        {"name": "Mekong Riverfront", "budget": 150}
    ],

    "Yasothon": [
        {"name": "Bun Bang Fai Rocket Festival (seasonal)", "budget": 200},
        {"name": "Wat Phra That Yakhu", "budget": 80},
        {"name": "Local cultural museums", "budget": 120},
        {"name": "River markets", "budget": 100},
        {"name": "Ubon Ratchathani nearby attractions (day trips)",
         "budget": 250}
    ],

    "Roi Et": [
        {"name": "Phra Maha Chedi Chai Mongkhon", "budget": 120},
        {"name": "Roi Et Central Plaza (observation tower)", "budget": 150},
        {"name": "Local wetlands and parks", "budget": 100},
        {"name": "Wat Burapharam", "budget": 80},
        {"name": "Community cultural centers", "budget": 100}
    ],

    "Kalasin": [
        {"name": "Sirindhorn Dinosaur Museum", "budget": 200},
        {"name": "Phu Phan National Park (parts)", "budget": 300},
        {"name": "Tham Faek Cave", "budget": 150},
        {"name": "Kalasin Lake (natural areas)", "budget": 100},
        {"name": "Local festivals and silk centers", "budget": 150}
    ],

    "Maha Sarakham": [
        {"name": "Phra That Na Dun (nearby)", "budget": 120},
        {"name": "Maha Sarakham Cultural Center", "budget": 100},
        {"name": "Local university events (Khon Kaen excursions)",
         "budget": 150},
        {"name": "Natural parks and small waterfalls", "budget": 150},
        {"name": "Silk-weaving villages", "budget": 120}
    ],

    "Khon Kaen": [
        {"name": "Phu Wiang Dinosaur Museum", "budget": 250},
        {"name": "Khon Kaen Night Market", "budget": 200},
        {"name": "Bueng Kaen Nakhon (lake park)", "budget": 100},
        {"name": "Wat Nong Wang (observation)", "budget": 120},
        {"name": "Khon Kaen National Museum", "budget": 150}
    ],

    "Chaiyaphum": [
        {"name": "Pa Hin Ngam National Park", "budget": 300},
        {"name": "Tat Ton National Park", "budget": 250},
        {"name": "Phu Laen Kha National Park", "budget": 300},
        {"name": "Local viewpoints and plateaus", "budget": 150},
        {"name": "Community cultural centers", "budget": 120}
    ],

    "Udon Thani": [
        {"name": "Ban Chiang Archaeological Site & Museum", "budget": 300},
        {"name": "Red Lotus Sea (Talay Bua Daeng) season", "budget": 250},
        {"name": "UD Town and night markets", "budget": 200},
        {"name": "Phu Foi Lom viewpoint", "budget": 200},
        {"name": "Mekong riverfront parks", "budget": 150}
    ],

    "Nong Bua Lamphu": [
        {"name": "Phu Kao-Phu Phan Kham National Park", "budget": 250},
        {"name": "Wat Tham Khuha Sawan", "budget": 100},
        {"name": "Local caves and cliffs", "budget": 150},
        {"name": "Rural markets and cultural villages", "budget": 120},
        {"name": "Seasonal festivals", "budget": 100}
    ],

    "Loei": [
        {"name": "Phu Kradueng National Park", "budget": 600},
        {"name": "Chiang Khan (riverside town)", "budget": 300},
        {"name": "Phu Rua National Park", "budget": 350},
        {"name": "Tat Sae Waterfall", "budget": 150},
        {"name": "Local coffee farms and viewpoints", "budget": 200}
    ],

    "Nong Khai": [
        {"name": "Sala Kaew Ku (Wat Khaek)", "budget": 200},
        {"name": "Mekong Riverfront & Naga Park", "budget": 150},
        {"name": "Tha Sadet Market", "budget": 120},
        {"name": "Buddha Park (Xieng Khuan, nearby Laos border)",
         "budget": 200},
        {"name": "Local ferry rides", "budget": 100}
    ],

    "Bueng Kan": [
        {"name": "Phu Langka National Park", "budget": 300},
        {"name": "Kaeng Khut Khu (rapids)", "budget": 150},
        {"name": "Pha Tak Suea (viewpoint)", "budget": 200},
        {"name": "Mekong viewpoints", "budget": 120},
        {"name": "Local cultural festivals", "budget": 100}
    ],

    "Sakon Nakhon": [
        {"name": "Phu Phan National Park (parts)", "budget": 300},
        {"name": "Wat Phupairoj (temple)", "budget": 120},
        {"name": "Thung Uthai (wetlands)", "budget": 150},
        {"name": "Sakon Nakhon Lake and shrine areas", "budget": 100},
        {"name": "Local crafts and markets", "budget": 120}
    ],

    "Nakhon Phanom": [
        {"name": "Mekong Riverfront & Phra That Phanom (nearby)",
         "budget": 200},
        {"name": "Wat Phra That Phanom (iconic site)", "budget": 150},
        {"name": "Nakhon Phanom Cultural Centre", "budget": 120},
        {"name": "Thung Nang Okay (fields)", "budget": 100},
        {"name": "River cruises and viewpoints", "budget": 200}
    ],

    "Mukdahan": [
        {"name": "Mukdahan Tower & Mekong River Park", "budget": 150},
        {"name": "Phu Pha Thoep National Park", "budget": 250},
        {"name": "King Rama IX Park (local)", "budget": 100},
        {"name": "Local ethnic villages", "budget": 180},
        {"name": "Cross-border markets (view)", "budget": 150}
    ],

    "Chiang Mai": [
        {"name": "Doi Suthep", "budget": 400},
        {"name": "Old City Temples", "budget": 200},
        {"name": "Chiang Mai Night Bazaar", "budget": 600},
        {"name": "Doi Inthanon National Park", "budget": 800},
        {"name": "Elephant Nature Park (ethical sanctuary)", "budget": 2500}
    ],

    "Lamphun": [
        {"name": "Wat Phra That Hariphunchai", "budget": 120},
        {"name": "Hariphunchai National Museum", "budget": 100},
        {"name": "Lamphun Old Town walk", "budget": 100},
        {"name": "Mae Ping River areas", "budget": 150},
        {"name": "Local textile centers", "budget": 150}
    ],

    "Lampang": [
        {"name": "Wat Phra That Lampang Luang", "budget": 150},
        {"name": "Thai Elephant Conservation Center (nearby)", "budget": 600},
        {"name": "Dhanabadee Ceramic Museum", "budget": 120},
        {"name": "Kiu Lom viewpoint", "budget": 200},
        {"name": "Lampang Night Market", "budget": 150}
    ],

    "Phrae": [
        {"name": "Wat Phra That Cho Hae", "budget": 120},
        {"name": "Phrae Old Town and wooden houses", "budget": 150},
        {"name": "Wiang Kosai National Park", "budget": 300},
        {"name": "Khun Nam Nang Non viewpoint", "budget": 200},
        {"name": "Local handicraft centers", "budget": 150}
    ],

    "Nan": [
        {"name": "Nan National Museum", "budget": 120},
        {"name": "Doi Phu Kha National Park", "budget": 500},
        {"name": "Wat Phumin", "budget": 100},
        {"name": "Sila Phet viewpoint", "budget": 200},
        {"name": "Nan Old Town and riverside", "budget": 150}
    ],

    "Phayao": [
        {"name": "Kwan Phayao Lake", "budget": 120},
        {"name": "Phu Langka National Park (parts)", "budget": 300},
        {"name": "Phu Sang Waterfall (nearby)", "budget": 250},
        {"name": "Wat Si Khom Kham", "budget": 100},
        {"name": "Local markets and cultural sites", "budget": 120}
    ],

    "Mae Hong Son": [
        {"name": "Pai (popular town)", "budget": 600},
        {"name": "Tham Pla (fish cave)", "budget": 150},
        {"name": "Doi Inthanon (western approaches)", "budget": 500},
        {"name": "Long-neck Karen villages (cultural)", "budget": 300},
        {"name": "Mae Hong Son Loop viewpoints", "budget": 400}
    ],

    "Chiang Rai": [
        {"name": "White Temple (Wat Rong Khun)", "budget": 200},
        {"name": "Blue Temple (Wat Rong Suea Ten)", "budget": 150},
        {"name": "Golden Triangle area", "budget": 400},
        {"name": "Doi Tung Royal Villa & Mae Fah Luang Garden",
         "budget": 300},
        {"name": "Chiang Rai Night Bazaar", "budget": 200}
    ],

    "Nakhon Sawan": [
        {"name": "Bueng Boraphet (large lake)", "budget": 200},
        {"name": "Wat Khiri Wong", "budget": 100},
        {"name": "Sawan Beach (local riverside)", "budget": 150},
        {"name": "Local parks and markets", "budget": 120},
        {"name": "Khao Nor viewpoint", "budget": 150}
    ],

    "Uthai Thani": [
        {"name": "Uthai Thani Old Town and Wat Sangkat Rattana Khiri",
         "budget": 120},
        {"name": "Huai Kha Khaeng Wildlife Sanctuary (parts)", "budget": 400},
        {"name": "Rajjaprabha Dam (nearby)", "budget": 300},
        {"name": "Local river markets", "budget": 100},
        {"name": "Thap Than viewpoints", "budget": 120}
    ],

    "Kamphaeng Phet": [
        {"name": "Kamphaeng Phet Historical Park", "budget": 200},
        {"name": "Khlong Lan Waterfall", "budget": 250},
        {"name": "Phra That Sao Thong", "budget": 100},
        {"name": "Local museums", "budget": 120},
        {"name": "Ancient city ruins walks", "budget": 150}
    ],

    "Tak": [
        {"name": "Mae Sot border market (shopping)", "budget": 300},
        {"name": "Taksin Maharat Park", "budget": 120},
        {"name": "Umphang (Thi Lo Su vicinity)", "budget": 800},
        {"name": "Koh Luang National Park areas", "budget": 250},
        {"name": "Local hill-tribe villages", "budget": 200}
    ],

    "Sukhothai": [
        {"name": "Sukhothai Historical Park", "budget": 300},
        {"name": "Ramkhamhaeng National Museum", "budget": 150},
        {"name": "Wat Si Chum", "budget": 120},
        {"name": "Local bicycle tours of ruins", "budget": 200},
        {"name": "Sukhothai Night Market", "budget": 150}
    ],

    "Phitsanulok": [
        {"name": "Wat Phra Si Rattana Mahathat (Phitsanulok)", "budget": 100},
        {"name": "Phu Hin Rong Kla National Park", "budget": 400},
        {"name": "Sakae Krang Riverfront", "budget": 120},
        {"name": "Folk museums and temples", "budget": 150},
        {"name": "Local food markets", "budget": 120}
    ],

    "Phetchabun": [
        {"name": "Phu Thap Boek", "budget": 400},
        {"name": "Khao Kho viewpoints & wind farm", "budget": 350},
        {"name": "Pa Hin Ngam National Park (parts)", "budget": 250},
        {"name": "Local coffee farms", "budget": 200},
        {"name": "Seasonal flower fields", "budget": 180}
    ],

    "Phichit": [
        {"name": "Bueng Si Fai (lake)", "budget": 120},
        {"name": "Wat Jong Kham", "budget": 100},
        {"name": "Local heritage walks", "budget": 120},
        {"name": "Khao Tha Phet viewpoint", "budget": 150},
        {"name": "Seasonal festivals", "budget": 100}
    ],

    "Nakhon Si Thammarat": [
        {"name": "Wat Phra Mahathat Woramahawihan", "budget": 120},
        {"name": "Khao Luang National Park", "budget": 400},
        {"name": "Thung Song Railway Market", "budget": 150},
        {"name": "Nakhon Si Thammarat National Museum", "budget": 120},
        {"name": "Local beaches (e.g., Khanom area nearby)", "budget": 300}
    ],

    "Krabi": [
        {"name": "Railay Beach", "budget": 1200},
        {"name": "Phi Phi Islands (day trip)", "budget": 1800},
        {"name": "Ao Nang Beach", "budget": 800},
        {"name": "Tiger Cave Temple (Wat Tham Suea)", "budget": 200},
        {"name": "Emerald Pool & Hot Springs", "budget": 400}
    ],

    "Phang Nga": [
        {"name": "Phang Nga Bay (James Bond Island tours)", "budget": 1500},
        {"name": "Similan Islands (seasonal diving)", "budget": 2500},
        {"name": "Khao Lak beaches", "budget": 800},
        {"name": "Thung Thalay Kaew National Park", "budget": 300},
        {"name": "Local canoe/kayak tours", "budget": 700}
    ],

    "Phuket": [
        {"name": "Patong Beach", "budget": 900},
        {"name": "Phang Nga Bay day trips", "budget": 1400},
        {"name": "Phuket Old Town", "budget": 300},
        {"name": "Big Buddha Phuket", "budget": 200},
        {"name": "Promthep Cape viewpoint", "budget": 150}
    ],

    "Surat Thani": [
        {"name": "Koh Samui", "budget": 2000},
        {"name": "Koh Phangan", "budget": 1500},
        {"name": "Koh Tao (diving)", "budget": 2200},
        {"name": "Ratchaprapha (Cheow Lan) Lake", "budget": 1200},
        {"name": "Ang Thong Marine Park", "budget": 1400}
    ],

    "Ranong": [
        {"name": "Raksawarin Hot Springs", "budget": 300},
        {"name": "Koh Phayam", "budget": 900},
        {"name": "Mangrove forests and boat tours", "budget": 400},
        {"name": "Rattanarangsan Palace (view)", "budget": 150},
        {"name": "Local seafood markets", "budget": 200}
    ],

    "Chumphon": [
        {"name": "Thung Wua Laen Beach", "budget": 300},
        {"name": "Mu Ko Chumphon National Park", "budget": 400},
        {"name": "Koh Tao day trips (from Chumphon)", "budget": 1500},
        {"name": "Chumphon National Museum", "budget": 120},
        {"name": "Local diving spots", "budget": 1000}
    ],

    "Songkhla": [
        {"name": "Samila Beach & Mermaid Statue", "budget": 150},
        {"name": "Songkhla Old Town", "budget": 120},
        {"name": "Tinsulanonda Bridge viewpoints", "budget": 100},
        {"name": "Songkhla National Museum", "budget": 100},
        {"name": "Thale Noi Waterfowl Park", "budget": 200}
    ],

    "Pattani": [
        {"name": "Pattani Central Mosque", "budget": 80},
        {"name": "Koh Lipe (accessible from nearby)(note: travel via Satun)",
         "budget": 1800},
        {"name": "Local cultural markets", "budget": 100},
        {"name": "Tung Prongthong (mangrove)", "budget": 150},
        {"name": "Historical sites and museums", "budget": 120}
    ],

    "Yala": [
        {"name": "Betong (mountain town)", "budget": 700},
        {"name": "Bannang Sata waterfalls", "budget": 200},
        {"name": "Local hill-tribe villages", "budget": 250},
        {"name": "Cultural centers", "budget": 120},
        {"name": "Betong Hot Springs", "budget": 200}
    ],

    "Narathiwat": [
        {"name": "Bang Lang Reservoir & Dam", "budget": 200},
        {"name": "Local markets and mosques", "budget": 100},
        {"name": "Budo-Su-ngai Padi National Park (parts)", "budget": 300},
        {"name": "Coastal fishing villages", "budget": 150},
        {"name": "Local cultural festivals", "budget": 120}
    ],

    "Satun": [
        {"name": "Tarutao National Marine Park", "budget": 2000},
        {"name": "Koh Lipe", "budget": 1800},
        {"name": "Lipe snorkeling and beaches", "budget": 1500},
        {"name": "Phetra National Park", "budget": 800},
        {"name": "Local night markets", "budget": 200}
    ],

    "Trang": [
        {"name": "Trang Islands (e.g., Koh Kradan)", "budget": 1200},
        {"name": "Trang Night Market", "budget": 150},
        {"name": "Thung Khai Botanical Garden", "budget": 200},
        {"name": "Hat Pak Meng Beach", "budget": 300},
        {"name": "Local caves and waterfalls", "budget": 250}
    ],

    "Phatthalung": [
        {"name": "Thale Noi Waterfowl Reserve", "budget": 200},
        {"name": "Phatthalung Mountain Viewpoints", "budget": 150},
        {"name": "Khuan Khanun Caves", "budget": 120},
        {"name": "Local culture and puppet shows", "budget": 100},
        {"name": "Songkhla Lake areas", "budget": 150}
    ],

    "Phetchaburi": [
        {"name": "Phra Nakhon Khiri (Khao Wang)", "budget": 200},
        {"name": "Cha-Am Beach", "budget": 300},
        {"name": "Tham Khao Luang Cave", "budget": 150},
        {"name": "Maruekhathaiyawan Palace", "budget": 200},
        {"name": "Local fruit orchards and vineyards", "budget": 180}
    ],

    "Prachuap Khiri Khan": [
        {"name": "Hua Hin Beach", "budget": 800},
        {"name": "Khao Sam Roi Yot National Park", "budget": 300},
        {"name": "Phraya Nakhon Cave", "budget": 250},
        {"name": "Cicada Market (Hua Hin)", "budget": 200},
        {"name": "Khao Takiab viewpoint", "budget": 150}
    ],

    "Ratchaburi": [
        {"name": "Damnoen Saduak Floating Market (nearby)", "budget": 300},
        {"name": "Khao Ngu Stone Park", "budget": 150},
        {"name": "Ratchaburi National Museum", "budget": 120},
        {"name": "Wat Khanon (local)", "budget": 100},
        {"name": "Local vineyards and caves", "budget": 250}
    ],

    "Kanchanaburi": [
        {"name": "Erawan National Park", "budget": 400},
        {"name": "Hellfire Pass Memorial Museum", "budget": 150},
        {"name": "Bridge on the River Kwai", "budget": 200},
        {"name": "Sai Yok National Park", "budget": 300},
        {"name": "JEATH War Museum", "budget": 120}
    ],

    "Suphan Buri": [
        {"name": "Sam Chuk Market (nearby)", "budget": 150},
        {"name": "Dragon Descendants Museum", "budget": 120},
        {"name": "Bueng Chawak Aquarium", "budget": 200},
        {"name": "Wat Pa Lelai Worawihan", "budget": 80},
        {"name": "Local riverside markets", "budget": 120}
    ],

    "Nakhon Pathom": [
        {"name": "Phra Pathom Chedi", "budget": 100},
        {"name": "Jesada Technik Museum", "budget": 300},
        {"name": "Sanam Chandra Palace (nearby)", "budget": 200},
        {"name": "Local fruit orchards", "budget": 150},
        {"name": "Cultural fairs and markets", "budget": 120}
    ],

    "Samut Sakhon": [
        {"name": "Mahachai Market & Railway Market (nearby)", "budget": 150},
        {"name": "Local fish markets", "budget": 120},
        {"name": "Wat Pho Bang Khla (nearby)", "budget": 100},
        {"name": "Suan Son Beach (local)", "budget": 100},
        {"name": "Mangrove learning centers", "budget": 150}
    ],

    "Samut Songkhram": [
        {"name": "Amphawa Floating Market", "budget": 250},
        {"name": "Maeklong Railway Market", "budget": 200},
        {"name": "Bang Kung Camp", "budget": 120},
        {"name": "Wat Bang Kung", "budget": 100},
        {"name": "Local boat tours", "budget": 200}
    ],

    "Pattaya (Chonburi)": [
        {"name": "Pattaya Beach & Walking Street", "budget": 800},
        {"name": "Sanctuary of Truth", "budget": 600},
        {"name": "Coral Island (Koh Larn)", "budget": 1200},
        {"name": "Nong Nooch Garden", "budget": 700},
        {"name": "Pattaya Floating Market", "budget": 300}
    ],

    "(Reserved)": []
}

provinces = [
    "Krabi", "Chiang Rai", "Nakhon Ratchasima", "Udon Thani",
    "Khon Kaen", "Rayong",
    "Pattani", "Trang", "Surat Thani", "Nakhon Si Thammarat", "Ayutthaya",
    "Chonburi", "Phetchaburi", "Hua Hin", "Loei", "Mae Hong Son", "Lampang",
    "Sukhothai", "Tak", "Kanchanaburi", "Ratchaburi", "Suphan Buri",
    "Saraburi",
    "Phetchabun", "Nakhon Sawan", "Phitsanulok", "Phichit", "Nakhon Pathom",
    "Pathum Thani", "Nonthaburi", "Samut Prakan", "Samut Sakhon",
    "Samut Songkhram",
    "Prachuap Khiri Khan", "Ranong", "Phang Nga", "Satun", "Songkhla", "Yala",
    "Narathiwat", "Chachoengsao", "Chanthaburi", "Trat", "Nakhon Nayok",
    "Sa Kaeo",
    "Prachinburi", "Ubon Ratchathani", "Amnat Charoen", "Yasothon",
    "Si Sa Ket",
    "Mukdahan", "Kalasin", "Sakon Nakhon", "Nong Khai", "Bueng Kan",
    "Nong Bua Lamphu",
    "Phrae", "Nan", "Phayao", "Uttaradit", "Kamphaeng Phet", "Chainat",
    "Sing Buri",
    "Ang Thong", "Lopburi", "Phra Nakhon Si Ayutthaya", "Nakhon Phanom",
    "Surin", "Buriram", "Roi Et", "Chumphon"
]

for province in provinces:
    if province not in travel_data:
        travel_data[province] = [
            {"name": f"{province} Attraction {i}", "budget":
             random.randint(0, 300)}
            for i in range(1, 11)
        ]


def generate_movies(total=100) -> list:
    base = [
        ("Inception", 148), ("Interstellar", 169), ("The Dark Knight", 152),
        ("Parasite", 132), ("Your Name", 106), ("Spirited Away", 125),
        ("Avengers: Endgame", 181), ("Coco", 105), ("La La Land", 128),
        ("The Matrix", 136), ("Titanic", 195), ("Pulp Fiction", 154),
        ("The Shawshank Redemption", 142), ("Forrest Gump", 144),
        ("Fight Club", 139), ("The Godfather", 175), ("Joker", 122),
        ("The Lion King", 118), ("Frozen", 102), ("Up", 96),
        ("Inside Out", 95), ("Soul", 100), ("The Incredibles", 115),
        ("Finding Nemo", 100), ("Toy Story", 81), ("Toy Story 3", 103),
        ("Cars", 117), ("Zootopia", 108), ("Monsters, Inc.", 92),
        ("Doctor Strange", 115), ("Iron Man", 126), ("Black Panther", 134),
        ("Thor: Ragnarok", 130), ("Guardians of the Galaxy", 121),
        ("Captain America: Civil War", 147), ("The Avengers", 143),
        ("Shutter Island", 138), ("Django Unchained", 165),
        ("The Wolf of Wall Street", 180), ("Catch Me If You Can", 141),
        ("The Prestige", 130), ("Memento", 113), ("Tenet", 150),
        ("The Social Network", 120), ("Whiplash", 107),
        ("The Grand Budapest Hotel", 99), ("The Revenant", 156),
        ("The Martian", 144), ("Gravity", 91), ("Blade Runner 2049", 163),
        ("Her", 126), ("Ex Machina", 108), ("Arrival", 116),
        ("Dune", 155), ("The Imitation Game", 114), ("1917", 119),
        ("Oppenheimer", 180), ("Barbie", 114), ("The Batman", 176),
        ("John Wick", 101), ("John Wick 2", 122), ("John Wick 3", 130),
        ("Deadpool", 108), ("Logan", 137), ("The Hunger Games", 142),
        ("Catching Fire", 146), ("Mockingjay", 137),
        ("Twilight", 122), ("New Moon", 130), ("Breaking Dawn", 115),
        ("Harry Potter and the Sorcerer’s Stone", 152),
        ("Chamber of Secrets", 161), ("Prisoner of Azkaban", 142),
        ("Goblet of Fire", 157), ("Order of the Phoenix", 138),
        ("Half-Blood Prince", 153), ("Deathly Hallows Part 1", 146),
        ("Deathly Hallows Part 2", 130), ("Fantastic Beasts", 132),
        ("The Hobbit: An Unexpected Journey", 169),
        ("The Hobbit: Desolation of Smaug", 161),
        ("The Hobbit: Battle of the Five Armies", 144),
        ("The Lord of the Rings: Fellowship", 178),
        ("The Two Towers", 179), ("The Return of the King", 201),
        ("Spider-Man: Homecoming", 133), ("Far From Home", 129),
        ("No Way Home", 148), ("Doctor Strange: Multiverse", 126),
        ("Ant-Man", 118), ("Ant-Man and the Wasp", 125),
        ("Shang-Chi", 132), ("Eternals", 157),
        ("Guardians Vol. 3", 150), ("Black Widow", 134),
        ("Captain Marvel", 123), ("The Flash", 144),
        ("Aquaman", 143), ("Wonder Woman", 141)
    ]
    movies = [{"title": t, "duration": d} for t, d in base[:total]]
    return movies



def generate_foods(total=100) -> dict:
    base = [
        {"name": "Pad Thai with Shrimp", "ingredients":
         {"Noodles": "100 g", "Shrimp": "3 pcs"}, "price": 80},
        {"name": "Tom Yum Goong", "ingredients":
         {"Shrimp": "6 pcs", "Lemongrass": "2 stalks"}, "price": 120},
        {"name": "Green Curry Chicken", "ingredients":
         {"Chicken": "200 g", "Coconut milk": "1 cup"}, "price": 110},
        {"name": "Som Tum", "ingredients":
         {"Papaya": "200 g", "Peanut": "2 tbsp"}, "price": 60},
        {"name": "Massaman Curry", "ingredients":
         {"Beef": "200 g", "Potato": "1"}, "price": 130},
    ]


    extra_foods = [
        "Khao Pad", "Pad Krapow Moo", "Khao Soi", "Mango Sticky Rice",
        "Satay Chicken",
        "Tom Kha Gai", "Boat Noodles", "Laab Moo", "Fried Rice Crab", "Rad Na Noodles",
        "Thai Omelette", "Coconut Ice Cream", "Fried Banana", "Khao Man Gai", "Nam Tok Neua"
    ]

    foods = base.copy()
    while len(foods) < total:
        name = random.choice(extra_foods)
        ingredients = {"Main": "150 g", "Sauce": "2 tbsp"}
        price = random.randint(50, 250)
        foods.append({"name": name, "ingredients": ingredients,
                      "price": price})

    return foods[:total]


movie_data = generate_movies(100)
food_data = generate_foods(100)


def get_movie_recommendation():
    movie = random.choice(movie_data)
    return movie


def get_food_recommendation(budget: int) -> str:
    options = [f for f in food_data if f["price"] <= budget]
    if not options:
        return "No food within your budget. Try increasing your budget!"
    food = random.choice(options)
    ingredients = "\n".join([f" - {key} d: {value}"
                             for key, value in food["ingredients"].items()])
    return f" Dish: {food['name']}\
        (Cost: {food['price']}THB)\nIngredients:\n{ingredients}"


def get_travel_recommendation(city: str, budget: int) -> str:
    if city not in travel_data:
        return " No data for '{city}'. Try: {available}, etc."
    options = [p for p in travel_data[city] if p["budget"] <= budget]
    if not options:
        return " No places in {city} within {budget} THB budget."
    place = random.choice(options)
    return f" Visit: {place['name']} (Approx. {place['budget']} THB)"


def main():
    print(" Welcome to Smart Weekend Planner ")
    name = input("Your name (input alphabet in english)")
    city = input("Your province (input alphabet 'start with "
                 "a capital letter in English' Ex:Chiang Mai): ")
    budget = int(input("Your budget (input only positive integern THB): "))

    while True:

        print("\n1. Watch a Movie ")
        print("2. Cook Something ")
        print("3. Go on a Trip ")
        print("4. Random Activity ")
        choice = input("Please enter your choice 1, 2, 3, or 4:")
    
        print("\nRecommendation")
        if choice == "1":
            print(get_movie_recommendation())
        elif choice == "2":
            print(get_food_recommendation(budget))
        elif choice == "3":
            print(get_travel_recommendation(city, budget))
        elif choice == "4":
            option = random.choice(["movie", "food", "travel"])
            if option == "movie":
                print(get_movie_recommendation())
            elif option == "food":
                print(get_food_recommendation(budget))
            else:
                print( get_travel_recommendation(city, budget))
        else:
            print("Invalid choice! Please enter 1, 2, 3, or 4 ")

        again = input("\nTry again? (choose only y or n): ").lower()
        if again != "y":
            print(f"\nThanks for using Smart Weekend Planner, {name}")

            break

if __name__ == "__main__":
    main()


