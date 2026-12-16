# V2.1 additions. Hooks are short desire-first lines built only from facts already in our guides / places_def / ourtake.
HOOK={
"otaru-canal":"Watch a whole canal glow under 63 gas lamps.",
"otaru-snow-light":"Walk a canal lined with candles, one week each February.",
"sankaku-market":"Eat a seafood bowl one minute from the train.",
"otaru-aquarium":"Watch penguins walk across the snow at kids' eye level.",
"nikka-yoichi":"Taste Single Malt Yoichi where it's made, on a free tour.",
"asahiyama-zoo":"Stand a step away as penguins march through the snow.",
"blue-pond":"See white trees glow blue over the snow after dark.",
"shirahige-falls":"Watch a waterfall pour blue into the river.",
"ningle-terrace":"Wander a forest path of little lit craft cabins at dusk.",
"furano-cheese":"Make your own butter, then eat pizza from the oven.",
"furano-winery":"Taste Furano wine for free on a hill above town.",
"jigokudani":"Walk into a steaming volcanic valley, lit by lanterns at night.",
"jozankei":"Soak in an onsen town in a snowy river gorge, an hour from Sapporo.",
"hoheikyo":"Bathe in one of Japan's largest open-air baths at the end of the valley.",
"shikotsu-ice":"Walk among ice sculptures made from lake water, glowing at dusk.",
"shiroi-koibito":"Watch Hokkaido's famous cookies being made, then stay for the free lights.",
"beer-museum":"Step inside Sapporo's red-brick beer museum, then taste in the hall.",
"beer-garden":"Two hours of all-you-can-eat lamb barbecue next to the beer museum.",
"odori-park":"See giant snow sculptures fill the city centre each February.",
"tv-tower":"Look straight down Odori Park from the tower at its end.",
"moiwa":"Watch Sapporo light up below you at sunset.",
"nijo-market":"Start the day with a seafood bowl in the city centre.",
"curb-market":"Eat where Sapporo locals go instead of Nijo.",
"dome-snow":"Sled and tube in the snow, one subway ride from the city.",
"takino":"Slide down a free 200 m snow tube run.",
"teine":"Try your first ski or snow tube on a slope built for beginners.",
"tomamu-ice":"Drink at a bar made of ice, with fireworks every night.",
"sounkyo-ice":"Walk through glowing towers of ice in a mountain gorge after dark.",
"abashiri-aurora":"Sail through drift ice on the Sea of Okhotsk.",
"hakodate-asaichi":"Fish for squid at a 250-shop morning market.",
"mt-hakodate":"See Hakodate's night view, best 30 minutes after sunset.",
"goryokaku":"Walk a star-shaped fort lined with cherry blossoms.",
"matsumae-castle":"See 250 kinds of cherry blossom around Hokkaido's only Japanese-style castle.",
"park-hyatt-niseko":"Ski from your hotel door at Hanazono.",
"daimaru-sapporo":"Find Hokkaido's sweets and bento under one roof at Sapporo Station.",
}
# photo strength for Inspire: 3 = strong, 2 = good, 1 = fine for cards only, 0 = keep out of Inspire
PHOTO={k:3 for k in "blue-pond abashiri-aurora asahiyama-zoo sounkyo-ice shikotsu-ice shirahige-falls otaru-canal otaru-snow-light ningle-terrace moiwa mt-hakodate jigokudani jozankei odori-park goryokaku matsumae-castle".split()}
PHOTO.update({k:2 for k in "hoheikyo dome-snow teine sankaku-market furano-cheese hakodate-asaichi".split()})
PHOTO.update({k:1 for k in "daimaru-sapporo tv-tower nikka-yoichi shiroi-koibito park-hyatt-niseko furano-winery nijo-market".split()})
PHOTO.update({k:0 for k in "beer-museum otaru-aquarium takino tomamu-ice".split()})
# closed days stated in our guides
CLOSED={"asahiyama-zoo":[["2026-12-30","2027-01-01"]]}
# new licensed photos (Wikimedia Commons), with full credit
NEWIMG={
"sankaku-market":("https://upload.wikimedia.org/wikipedia/commons/thumb/2/25/%E4%B8%89%E8%A7%92%E5%B8%82%E5%A0%B4%2C_%E5%B0%8F%E6%A8%BD%2C_%E5%8C%97%E6%B5%B7%E9%81%93%2C_%E6%97%A5%E6%9C%AC%2C_Otaru%2C_Hokkaido%2C_Japan%2C_%E3%81%8A%E3%81%9F%E3%82%8B%E3%81%97%2C_%E3%81%BB%E3%81%A3%E3%81%8B%E3%81%84%E3%81%A9%E3%81%86%2C_%E3%81%AB%E3%81%A3%E3%81%BD%E3%82%93%2C_%E3%81%AB%E3%81%BB%E3%82%93_%2847026024054%29.jpg/1280px-%E4%B8%89%E8%A7%92%E5%B8%82%E5%A0%B4%2C_%E5%B0%8F%E6%A8%BD%2C_%E5%8C%97%E6%B5%B7%E9%81%93%2C_%E6%97%A5%E6%9C%AC%2C_Otaru%2C_Hokkaido%2C_Japan%2C_%E3%81%8A%E3%81%9F%E3%82%8B%E3%81%97%2C_%E3%81%BB%E3%81%A3%E3%81%8B%E3%81%84%E3%81%A9%E3%81%86%2C_%E3%81%AB%E3%81%A3%E3%81%BD%E3%82%93%2C_%E3%81%AB%E3%81%BB%E3%82%93_%2847026024054%29.jpg","Photo: bryan... via Wikimedia Commons, CC BY-SA 2.0"),
"nijo-market":("https://upload.wikimedia.org/wikipedia/commons/thumb/f/fc/Nijo_fish_Market_2014.jpg/1280px-Nijo_fish_Market_2014.jpg","Photo: Wing1990hk via Wikimedia Commons, CC BY 3.0"),
"furano-cheese":("https://upload.wikimedia.org/wikipedia/commons/thumb/b/b4/Pizza_in_Furano_01.jpg/1280px-Pizza_in_Furano_01.jpg","Photo: Douglas Perkins via Wikimedia Commons, CC0 (pizza at the Cheese Factory)"),
"daimaru-sapporo":("https://upload.wikimedia.org/wikipedia/commons/thumb/1/1c/Daimaru_Sapporo_Supermarket_kiosk_2014.jpg/1280px-Daimaru_Sapporo_Supermarket_kiosk_2014.jpg","Photo: Wpcpey via Wikimedia Commons, CC BY-SA 4.0"),
}
GKIND={"Getting around":"transport","Getting there":"transport","Station guide":"transport","Luggage":"transport","Where to stay":"stay","Budget stays":"stay",
"Day trips":"daytrip","Day trip":"daytrip","Day plans":"daytrip","Food":"food","Local food":"food","Eat like a local":"food","Eat and explore":"food",
"Season":"season","Seasons":"season","Seasonal":"season","Things to do":"todo","Families":"todo","Groups":"todo","Nightlife":"todo","Neighbourhood guide":"todo","Plan your trip":"plan"}
# checked one-way times from stations other than Sapporo (minutes, how), from our guides
FROMT={"st-otaru":{"nikka-yoichi":[30,"JR local to Yoichi, about 30 min (Yoichi guide)"],"otaru-aquarium":[20,"Bus 10 from Otaru Station, about 20 min (aquarium guide)"],
 "otaru-canal":[10,"About 10 min walk downhill (Otaru guide)"],"otaru-snow-light":[10,"About 10 min walk to the canal (Otaru guide)"],"sankaku-market":[1,"1 min from JR Otaru (Otaru guide)"]}}
