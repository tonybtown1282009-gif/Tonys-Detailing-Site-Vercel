"""
Long-form answers: the full FAQ page and the car-care guides.

Written to answer the questions people actually type into Google or ask an
AI assistant, in plain language, with Tony's real prices and policies. Prices
are never typed here — every answer that quotes a price is a format string
filled from the live price tables in app.py (see prices() in app.py's
context), so a price change updates every guide and FAQ at once.
"""

GUIDE_DATE = "2026-12-07"


def faq_groups(p):
    """FAQ page content, grouped. `p` is a dict of formatted prices."""
    return [
        ("Pricing & Booking", [
            ("How much does car detailing cost?",
             f"At Tony's Detailing, an Interior Detail starts at {p['interior']} for a sedan "
             f"({p['interior_suv']} SUV, {p['interior_truck']} truck), a Full Detail at {p['full']} "
             f"({p['full_suv']} SUV, {p['full_truck']} truck), and a Wash n' Wax at {p['wash']}. "
             f"Ceramic coating starts at {p['ceramic']} and headlight restoration is {p['headlight']} flat."),
            ("What's the difference between an Interior Detail and a Full Detail?",
             "An Interior Detail is the inside only: full vacuum of seats, floors and trunk, surface "
             "and console wipe-down, interior glass, vent cleaning and a deodorizing finish. "
             "A Full Detail is everything in the Interior Detail plus a full exterior wash, wheels, "
             "glass and a protection coat. For most people the Full Detail is the better value."),
            ("Why might there be an upcharge?",
             f"Base prices assume normal wear. Heavy pet hair (about {p['pet_hair']}), heavy staining "
             f"(about {p['staining']}), smoke or odor (about {p['smoke']}) and excessive debris take "
             "extra time and materials. Any upcharge is confirmed with you before work starts."),
            ("What payment methods do you accept?",
             "Cash, Zelle and Venmo. Payment is due after the work is finished and you're happy with it."),
            ("How far in advance should I book?",
             "A few days ahead is ideal, especially for weekends. We confirm within 24 hours. Please "
             "give at least 24 hours' notice to cancel or reschedule."),
            ("How long does a detail take?",
             "Most cars and SUVs take about 2 to 5 hours depending on the service and condition. "
             "Ceramic coating takes about six hours. RVs and boats can take a full day or more."),
            ("Do you offer maintenance plans?",
             f"Yes. Monthly visits start at {p['monthly']} and biweekly visits at {p['biweekly']} for a "
             "sedan. They keep a car clean between full details: exterior wash and dry, interior "
             "vacuum, mats, wipe-down and glass. They don't include extraction, stain, pet hair or "
             "odor treatment."),
            ("Can I get a quote before booking?",
             "Yes. The free quote form takes about two minutes, or call or text (216) 903-4783. "
             "Photos of the vehicle help us give you an accurate price."),
        ]),
        ("Mobile Service, Shop & Service Area", [
            ("Do you come to my house?",
             "Yes. Most of the year we come to your home or office and detail on site. In the coldest "
             "months we work out of our shop and you drop the car off."),
            ("What do you need from me for a mobile detail?",
             "A paved driveway or parking spot, access to the vehicle, a standard electrical outlet "
             "and, for some jobs, an outdoor water spigot. Tell us when you book if you're unsure."),
            ("Do I need to be home?",
             "No, not the whole time. We just need access to the vehicle and a place to work."),
            ("Can you detail on a gravel or dirt driveway?",
             "We work on paved driveways or concrete pads only, because mud and gravel get into the "
             "equipment and back onto the car. If you're on gravel, you can drop the car off with us."),
            ("What areas do you serve?",
             "We're based in Chardon, Ohio and serve all of Geauga County, all of Lake County and the "
             "eastern Cuyahoga County suburbs. There's no travel fee within about 15 miles of Chardon. "
             "From 15 to 25 miles out, the minimum is a Full Detail plus a $15–$25 travel fee."),
            ("What's your weather policy?",
             "Light conditions are usually fine. Heavy rain, storms or extreme cold can affect the "
             "result, so we may reschedule or move the job into the shop. We'll reach out as early "
             "as possible if anything changes."),
        ]),
        ("Interior Cleaning", [
            ("Can you get pet hair out?",
             "Yes. Pet hair is one of the most common things we remove. Heavy, embedded hair takes "
             f"extra time, so it adds about {p['pet_hair']}, confirmed before we start."),
            ("Can you remove stains from seats and carpet?",
             "Most food, drink and dirt stains come out with shampoo, steam and hot-water extraction. "
             "Some older stains, dye transfer and bleach spots are permanent, and we'll tell you up "
             "front what we expect to come out."),
            ("Do you remove smoke and odors?",
             "Yes. Odor removal starts with a deep clean of the source, then an odor treatment. Odor "
             "treatment runs about $40–$75 depending on severity, and heavy smoke may need more than "
             "one round."),
            ("Do you clean mold out of cars?",
             "Light mildew is handled during a normal interior detail. Heavy or widespread mold is a "
             "specialty job done in our shop over 1–3 days so everything can dry fully; it's quoted "
             "after inspection and typically runs $400–$600."),
            ("How long do seats and carpets take to dry?",
             "Usually a few hours, depending on temperature and airflow. In cold or humid weather, "
             "seat extractions are best done in the shop where drying is controlled."),
            ("How do I get white salt stains out of my car carpet?",
             "Salt stains are mineral deposits. A mix of warm water and white vinegar loosens them, "
             "but the dissolved salt has to be pulled out with extraction or it comes back as it "
             "dries. An interior detail with hot-water extraction removes it completely."),
        ]),
        ("Paint, Ceramic Coating & Headlights", [
            ("How long does ceramic coating last?",
             "We offer a 3-Year and an Elite 5-Year coating. How long it actually lasts depends on "
             "care: hand or touchless washes only, no automatic brush washes, and no harsh acidic cleaners."),
            ("How much does ceramic coating cost?",
             f"The 3-Year package starts at {p['ceramic']} for a sedan and the Elite 5-Year at "
             f"{p['ceramic5']}. Every package includes a wash, clay bar decontamination, an IPA "
             "wipe-down and a single-stage polish before the coating goes on."),
            ("Is ceramic coating worth it in Ohio?",
             "For a car you plan to keep, usually yes. Road salt, slush and grime release from a "
             "coated finish much more easily, so winter washes are faster and the clear coat stays "
             "protected. A coating protects the paint, not the underbody."),
            ("Ceramic coating vs. wax — what's the difference?",
             "Wax sits on top of the paint and wears off in weeks to a few months. A ceramic coating "
             "bonds to the clear coat and lasts years, with stronger water beading and easier washing."),
            ("Does paint correction remove scratches?",
             "It removes swirl marks, light scratches and oxidation by leveling the clear coat. "
             "Scratches deep enough to catch a fingernail usually can't be polished out completely."),
            ("How much is headlight restoration?",
             f"{p['headlight']} flat per set, any vehicle, either on its own or added to a detail."),
        ]),
        ("Winter & Undercoating", [
            ("What is Fluid Film undercoating?",
             "A lanolin-based coating sprayed on the frame, floor pans, brake and fuel lines and "
             "inner seams. It stays soft, creeps into gaps and keeps salt and moisture off bare metal."),
            ("When should I get my car undercoated?",
             "Before the salt season starts is ideal, then once a year. It can still be applied "
             "mid-winter; we wash the underbody first. We apply it on a lift at our shop."),
            ("Does undercoating stop rust?",
             "It slows new corrosion a lot, but it doesn't repair rust that's already there. Deep "
             "rust and rot are structural and need a body shop."),
            ("Should I wash my car in the winter?",
             "Yes. Washing every week or two, including the underbody, gets salt off before it does "
             "damage. Pick a day above freezing so doors and locks don't freeze shut."),
            ("Do you detail cars in the winter?",
             "Yes. In the coldest months we work out of our shop, so winter details aren't "
             "limited by the weather."),
        ]),
        ("About Tony's Detailing", [
            ("Who runs Tony's Detailing?",
             "Tony's Detailing is owner-operated by Tony and based in Chardon, Ohio, serving "
             "Geauga, Lake and eastern Cuyahoga County."),
            ("Are you rated well?",
             "Yes. Tony's Detailing has a 5.0-star rating on Google from local customers across "
             "Geauga, Lake and eastern Cuyahoga County."),
            ("Do you detail RVs and boats?",
             "Yes. Boats get four service stages priced per foot: Maintenance Wash from $250, Seasonal Wash & Seal from $400, Full Detail & 1-Step Polish from $750, and Restoration + Ceramic Coating from $1,400. RVs are quoted by size and condition."),
        ]),
    ]


GUIDES = [
    {
        "slug": "car-detailing-cost-northeast-ohio",
        "title": "How Much Does Car Detailing Cost in Northeast Ohio?",
        "desc": "Real car detailing prices in Northeast Ohio: interior, full detail, ceramic "
                "coating and add-ons, what changes the price, and how to compare quotes.",
        "intro": "Detailing prices vary a lot, and the cheapest quote isn't always the best deal. "
                 "Here's what detailing actually costs in Lake, Geauga and eastern Cuyahoga County, "
                 "what drives the price, and what to ask before you book.",
        "sections": [
            ("Typical prices at Tony's Detailing", [
                "An Interior Detail starts at {interior} for a sedan, {interior_suv} for an SUV and "
                "{interior_truck} for a large SUV or truck. A Full Detail, inside and out, starts at "
                "{full}, {full_suv} and {full_truck}. A Wash n' Wax (exterior only) starts at {wash}.",
                "Ceramic coating starts at {ceramic} for the 3-Year package and {ceramic5} for the "
                "Elite 5-Year. Headlight restoration is {headlight} flat. Paint correction and "
                "undercoating are quoted after we see the vehicle.",
                "For comparison, an established Mentor detailing shop lists full details at "
                "$275–$350, so mobile service doesn't have to cost more than a shop.",
            ]),
            ("What changes the price", [
                "Vehicle size is the biggest factor: a third-row SUV has much more surface area than "
                "a coupe. Condition is next. Heavy pet hair, deep stains, smoke odor or a car that "
                "hasn't been cleaned in years takes far longer than a well-kept daily driver.",
                "Distance matters for mobile service. We charge no travel fee within about 15 miles "
                "of Chardon; 15–25 miles out there's a $15–$25 fee and a Full Detail minimum.",
            ]),
            ("How to compare detailing quotes", [
                "Ask exactly what's included. Some cheap \"details\" are a quick vacuum and a spray "
                "wax. Ask whether vents, door jambs, glass and the trunk are covered, and whether "
                "stain treatment and extraction are included or extra.",
                "Ask whether upcharges are confirmed before the work starts. We confirm every price "
                "on arrival, before any work begins, so there are no surprises at the end.",
            ]),
        ],
        "faqs": [
            ("How much is a full car detail in Ohio?",
             "At Tony's Detailing a Full Detail starts at {full} for a sedan and {full_truck} for a "
             "large SUV or truck. An established Mentor shop lists full details at $275–$350."),
            ("Is mobile detailing more expensive?",
             "Not necessarily. Our Full Detail starts below what established local shops list, "
             "and there's no travel fee within about 15 miles of Chardon."),
        ],
        "links": [("/services", "All services & pricing"), ("/full-detail", "Full Detail"),
                  ("/interior-detailing", "Interior Detail"), ("/quote", "Get a free quote")],
    },
    {
        "slug": "road-salt-car-damage-ohio-winter",
        "title": "Road Salt and Your Car: A Northeast Ohio Winter Guide",
        "desc": "How road salt damages paint, underbodies and carpets in Ohio's snowbelt, and "
                "the simple steps that keep your car protected all winter.",
        "intro": "Lake and Geauga County sit in the snowbelt, and road crews use a lot of salt. "
                 "Salt keeps roads safe, but on your car it speeds up rust, dulls paint and leaves "
                 "white stains in the carpet. Here's how to stay ahead of it.",
        "sections": [
            ("What salt does to a car", [
                "Salt mixed with water speeds up corrosion on bare metal: the frame, brake and fuel "
                "lines, rocker panels and exhaust. The damage starts where you can't see it, "
                "underneath the car.",
                "On paint, salty road film sticks to the clear coat and dulls it. Inside, slush "
                "tracked in on boots dries into white mineral stains on carpet and mats.",
            ]),
            ("Before winter: protect it", [
                "Get a full detail in the fall so the paint goes into winter clean and sealed. A "
                "sealant or ceramic coating keeps salt film from bonding, which makes every winter "
                "wash easier.",
                "Have the underbody coated. Fluid Film undercoating keeps salt and moisture off the "
                "frame, brake lines and seams. Apply it before the salt season, then once a year.",
                "Swap in rubber all-weather mats to catch slush before it reaches the carpet.",
            ]),
            ("During winter: keep it off", [
                "Wash every week or two, including the underbody, on a day above freezing. Touchless "
                "or hand washes are safest for the paint.",
                "Knock slush off your boots and empty the rubber mats regularly. The longer salt "
                "water sits in carpet, the harder the stains are to remove.",
            ]),
            ("After winter: reset it", [
                "Once the salt trucks are done for the season, get a full detail: a thorough wash, "
                "clay decontamination to pull embedded grime off the paint, and an interior "
                "extraction to dissolve and remove the salt from the carpet.",
            ]),
        ],
        "faqs": [
            ("How do I protect my car from road salt?",
             "Seal the paint in the fall with a sealant or ceramic coating, undercoat the underbody, "
             "use rubber mats, and wash every week or two in winter, including the underbody."),
            ("How do I get salt stains out of car carpet?",
             "Warm water and white vinegar loosen salt stains, but the dissolved salt must be "
             "extracted or it reappears. An interior detail with hot-water extraction removes it."),
        ],
        "links": [("/undercoating", "Fluid Film undercoating"), ("/ceramic-coating", "Ceramic coating"),
                  ("/interior-detailing", "Interior Detail"), ("/geauga-county", "Geauga County")],
    },
    {
        "slug": "ceramic-coating-vs-wax-vs-sealant",
        "title": "Ceramic Coating vs. Wax vs. Sealant: What's Worth It in Ohio?",
        "desc": "The real differences between wax, paint sealant and ceramic coating: how long "
                "each lasts, what each costs, and which makes sense for Ohio drivers.",
        "intro": "All three put a protective layer on your paint. The difference is how long "
                 "that layer lasts and how much it resists salt, grime and UV. Here's how to pick.",
        "sections": [
            ("Wax", [
                "Wax adds warmth and gloss but sits on top of the paint and wears off in weeks to a "
                "few months, faster with frequent washing and winter weather. It's a good, "
                "inexpensive top-up, not long-term protection.",
            ]),
            ("Paint sealant", [
                "A synthetic sealant bonds better than wax and usually lasts a few months. Our Full "
                "Detail includes a protection coat, which is a good fit if you detail every season.",
            ]),
            ("Ceramic coating", [
                "A ceramic coating chemically bonds to the clear coat and lasts years with proper "
                "care. Water beads and sheets off, and salt film, bird droppings and grime release "
                "much more easily. We offer a 3-Year coating from {ceramic} and an Elite 5-Year "
                "from {ceramic5}, each with a wash, clay decontamination and a polish first.",
                "A coating locks in whatever condition the paint is in, so swirls should be polished "
                "out first. Our packages include a single-stage polish; deeper correction is quoted "
                "separately.",
            ]),
            ("Which should you choose?", [
                "Leasing or trading soon: a sealant with each detail is plenty. Keeping the car for "
                "years, or tired of washing salt off every week: a ceramic coating pays for itself "
                "in time saved and paint that still looks new when you sell.",
            ]),
        ],
        "faqs": [
            ("How long does ceramic coating last?",
             "We offer 3-Year and Elite 5-Year coatings. Lifespan depends on care: hand or touchless "
             "washes only, and no harsh acidic cleaners."),
            ("Is ceramic coating better than wax?",
             "For durability, yes. Wax lasts weeks to a few months; a ceramic coating lasts years and "
             "makes washing much easier."),
        ],
        "links": [("/ceramic-coating", "Ceramic coating packages"), ("/paint-correction", "Paint correction"),
                  ("/full-detail", "Full Detail"), ("/quote", "Get a free quote")],
    },
    {
        "slug": "fluid-film-vs-rubberized-undercoating",
        "title": "Fluid Film vs. Rubberized Undercoating: Which Is Better for Ohio?",
        "desc": "How Fluid Film compares to rubberized undercoating for rust protection in Ohio "
                "winters: how each works, how long it lasts, and which to choose.",
        "intro": "Undercoating is one of the best things you can do for a vehicle that sees Ohio "
                 "road salt. But not all undercoating works the same way.",
        "sections": [
            ("Rubberized undercoating", [
                "Rubberized coatings dry hard. They resist stone chips and deaden road noise, but if "
                "they crack or are sprayed over existing rust, moisture can get trapped behind them "
                "and rust continues out of sight.",
            ]),
            ("Fluid Film", [
                "Fluid Film is lanolin-based and never fully dries. It stays soft, creeps into seams "
                "and pinch welds, and pushes moisture out instead of sealing it in. It can be applied "
                "over light surface rust to slow it down.",
                "Because it stays soft, it gradually wears off and should be reapplied every year, "
                "ideally before salt season.",
            ]),
            ("Which should you choose?", [
                "For most daily drivers and trucks in Northeast Ohio, an annual oil-based coating "
                "like Fluid Film is the safer choice, because it can't trap moisture against the metal. "
                "We apply Fluid Film on a lift at our shop for full coverage of the frame, floor "
                "pans, brake and fuel lines and inner seams.",
            ]),
        ],
        "faqs": [
            ("How often should Fluid Film be applied?",
             "Once a year, ideally in the fall before road salt season."),
            ("Can you apply undercoating over rust?",
             "Fluid Film can go over light surface rust to slow it down. It doesn't repair rust "
             "that's already there; structural rust needs a body shop."),
        ],
        "links": [("/undercoating", "Fluid Film undercoating"), ("/guides/road-salt-car-damage-ohio-winter", "Road salt winter guide"),
                  ("/lake-county", "Lake County"), ("/quote", "Get a free quote")],
    },
    {
        "slug": "how-often-should-you-detail-your-car",
        "title": "How Often Should You Detail Your Car in Ohio?",
        "desc": "A simple seasonal detailing schedule for Ohio drivers, and the signs your "
                "car needs a detail sooner.",
        "intro": "Most cars do well with a full detail two to four times a year. In Northeast "
                 "Ohio, the seasons make the timing easy to plan.",
        "sections": [
            ("A seasonal schedule", [
                "Spring: a full detail after the salt season, with clay decontamination outside and "
                "extraction inside to pull out salt and winter grime.",
                "Fall: a full detail and paint protection before winter, plus undercoating for "
                "vehicles you keep through the salt season.",
                "Summer and mid-winter: a maintenance visit or interior detail as needed. Monthly "
                "maintenance visits start at {monthly} for a sedan.",
            ]),
            ("Signs you need a detail now", [
                "Lingering odors, visible stains, pet hair woven into the carpet, a gritty feel when "
                "you run your hand over clean paint, or water that no longer beads. Getting ahead of "
                "these is cheaper than fixing them once they set in.",
            ]),
        ],
        "faqs": [
            ("How often should I get my car detailed?",
             "Two to four full details a year works for most drivers: spring after the salt, fall "
             "before winter, and in between as needed."),
            ("How often should I wash my car in winter?",
             "Every week or two, including the underbody, on a day above freezing."),
        ],
        "links": [("/services", "Maintenance plans & pricing"), ("/full-detail", "Full Detail"),
                  ("/service-area", "Service area"), ("/quote", "Get a free quote")],
    },
    {
        "slug": "remove-pet-hair-stains-odors-car-interior",
        "title": "How to Get Pet Hair, Stains and Odors Out of Your Car",
        "desc": "What works (and what doesn't) for pet hair, seat stains, salt stains and odors "
                "in a car interior, and when it's time to call a detailer.",
        "intro": "Interiors take the most abuse: dogs, kids, coffee, gym bags and winter slush. "
                 "Here's what you can do yourself and what usually needs professional tools.",
        "sections": [
            ("Pet hair", [
                "A rubber glove or pumice-style pet hair stone pulls hair out of carpet better than a "
                "vacuum alone. Hair woven deep into the fabric usually needs a pro; in a detail, "
                "heavy pet hair adds about {pet_hair} for the extra time.",
            ]),
            ("Seat and carpet stains", [
                "Blot fresh spills; don't scrub, which spreads them. Most food, drink and dirt stains "
                "come out with shampoo and hot-water extraction, which lifts the dirt out of the "
                "fabric instead of pushing it deeper. Dye transfer and bleach spots are usually permanent.",
            ]),
            ("Salt stains", [
                "Warm water with white vinegar dissolves the white salt line, but the salt has to be "
                "extracted or it wicks back to the surface as the carpet dries.",
            ]),
            ("Odors", [
                "Air fresheners only cover odors. Real odor removal means cleaning the source "
                "(carpet, seats, headliner, vents) and then treating what's left. Our odor treatment "
                "runs about $40–$75 depending on severity.",
            ]),
        ],
        "faqs": [
            ("What's the best way to remove dog hair from a car?",
             "A rubber glove or pet hair stone before vacuuming. Deeply embedded hair usually needs a "
             "professional interior detail."),
            ("Can a detailer remove smoke smell?",
             "Yes. Deep cleaning the source plus an odor treatment removes most smoke odor; heavy "
             "smoke may need more than one round."),
        ],
        "links": [("/interior-detailing", "Interior Detail"), ("/faq", "All FAQs"),
                  ("/reviews", "Customer reviews"), ("/quote", "Get a free quote")],
    },
]

GUIDE_BY_SLUG = {g["slug"]: g for g in GUIDES}
