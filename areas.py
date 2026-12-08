"""
Service-area data: every city, village and township we serve in Lake County,
Geauga County and eastern Cuyahoga County.

Each town gets its own page (templates/town.html) built from this data. The
`blurb` is written per town on purpose — a page that only swaps the town name
is what search engines throw out. Everything else on a town page (distance,
travel tier, nearby towns, FAQs) is computed from real data: driving tiers
come from static/data/service-zips.json, the same file the booking form uses.

Coordinates are approximate town centres, used only to list nearby towns.
"""

import json
import math
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "static", "data", "service-zips.json")) as _f:
    ZIP_MILES = json.load(_f)

STANDARD_MI = 15
EXTENDED_MI = 25

# Shop address. Leave street blank until confirmed; pages only show the shop
# when it is filled in.
SHOP = {
    "street": "",
    "city": "",
    "zip": "",
    "lat": None,
    "lng": None,
}

COUNTIES = {
    "lake": {
        "slug": "lake-county",
        "name": "Lake County",
        "title": "Car Detailing in Lake County, OH — Mobile & Shop",
        "h1": "Car Detailing in Lake County, Ohio",
        "desc": "Mobile car detailing, ceramic coating and Fluid Film undercoating "
                "across Lake County, Ohio — Mentor, Willoughby, Painesville, "
                "Eastlake, Willowick, Wickliffe, Madison and every town between.",
        "intro": "Lake County runs along the Lake Erie shoreline from Wickliffe to "
                 "Madison, and the lake shapes how cars wear here: lake-effect snow, "
                 "heavy road salt from November to March, and damp air off the water "
                 "most of the year. We detail across the whole county — in your "
                 "driveway when the weather allows, and at our shop in the winter.",
    },
    "geauga": {
        "slug": "geauga-county",
        "name": "Geauga County",
        "title": "Car Detailing in Geauga County, OH — Chardon Based",
        "h1": "Car Detailing in Geauga County, Ohio",
        "desc": "Chardon-based car detailing serving all of Geauga County — "
                "Chesterland, Bainbridge, Russell, Newbury, Burton, Middlefield, "
                "Auburn and more. Interior, full detail, ceramic and undercoating.",
        "intro": "We're based in Chardon, so Geauga County is home turf. It's also "
                 "the heart of Northeast Ohio's snowbelt — more snow, more salt, and "
                 "more long gravel and country roads than anywhere else we work. "
                 "Most of the county is within 15 miles of us, which means no travel "
                 "fee for nearly every town.",
    },
    "cuyahoga": {
        "slug": "east-cuyahoga-county",
        "name": "Eastern Cuyahoga County",
        "title": "Car Detailing in Eastern Cuyahoga County, OH",
        "h1": "Car Detailing on Cleveland's East Side",
        "desc": "Mobile car detailing and ceramic coating in eastern Cuyahoga County "
                "— Chagrin Falls, Pepper Pike, Beachwood, Solon, Lyndhurst, Mayfield, "
                "Euclid and the Heights.",
        "intro": "From the Chagrin Valley villages to Beachwood, Solon and the "
                 "Heights, the eastern suburbs of Cuyahoga County are a big part of "
                 "our work — especially ceramic coating and paint correction on cars "
                 "people want to keep looking new.",
    },
}

# tags: lake (Lake Erie shoreline), snowbelt, rural (gravel/farm roads common),
# estate (large lots, long drives), commuter (I-90/Route 2/I-271 traffic),
# older (older homes — tight drives, street parking), boats (marinas nearby),
# amish (Amish country — buggies and gravel roads)
TOWNS = [
    # ── Lake County ─────────────────────────────────────────────────
    {"slug": "mentor", "name": "Mentor", "county": "lake", "kind": "city", "zip": "44060",
     "lat": 41.666, "lng": -81.340, "tags": ["commuter", "lake"],
     "blurb": "Mentor is Lake County's largest city, and the cars here work hard — "
              "Route 2 and I-90 commutes, Great Lakes Mall parking lots, and winters "
              "that coat everything in salt. A full detail resets a daily driver after "
              "a long winter, and ceramic coating makes washing the salt off far easier."},
    {"slug": "mentor-on-the-lake", "name": "Mentor-on-the-Lake", "county": "lake", "kind": "city", "zip": "44060",
     "lat": 41.712, "lng": -81.361, "tags": ["lake"],
     "blurb": "Mentor-on-the-Lake sits right on Lake Erie, and cars parked a few blocks "
              "from the water deal with damp air, wind-blown grit and, in winter, a "
              "steady film of road salt. A sealant or ceramic coating makes a real "
              "difference here — water and grime slide off instead of sitting on the paint."},
    {"slug": "willoughby", "name": "Willoughby", "county": "lake", "kind": "city", "zip": "44094",
     "lat": 41.640, "lng": -81.406, "tags": ["commuter"],
     "blurb": "From downtown Willoughby to the neighborhoods off Route 20 and Lost "
              "Nation Road, family SUVs and commuter cars in Willoughby usually need "
              "the same things — interiors that have seen a year of kids, sports and "
              "coffee, and exteriors that need the salt and brake dust stripped off."},
    {"slug": "willoughby-hills", "name": "Willoughby Hills", "county": "lake", "kind": "city", "zip": "44094",
     "lat": 41.598, "lng": -81.418, "tags": ["estate", "commuter"],
     "blurb": "Willoughby Hills mixes wooded lots along SOM Center Road (Route 91) with "
              "quick access to I-90 and I-271. Tree cover means sap and pollen on the "
              "paint, and longer driveways are no problem — we bring the extraction "
              "gear and equipment to you."},
    {"slug": "wickliffe", "name": "Wickliffe", "county": "lake", "kind": "city", "zip": "44092",
     "lat": 41.605, "lng": -81.469, "tags": ["commuter", "older"],
     "blurb": "Wickliffe sits on the western edge of Lake County along Euclid Avenue "
              "and I-90, one of the closest towns to our winter shop. Plenty of "
              "Wickliffe homes have shorter driveways, so if space is tight we can "
              "work at the curb or you can drop the car off with us instead."},
    {"slug": "willowick", "name": "Willowick", "county": "lake", "kind": "city", "zip": "44095",
     "lat": 41.633, "lng": -81.468, "tags": ["lake", "older"],
     "blurb": "Willowick is a compact lakeshore city between Wickliffe and Eastlake, "
              "close to our winter shop. Between Lake Erie air and Lake Shore Boulevard "
              "salt, paint here takes a beating — an annual clay and sealant, or a "
              "ceramic coating, keeps it from dulling out."},
    {"slug": "eastlake", "name": "Eastlake", "county": "lake", "kind": "city", "zip": "44095",
     "lat": 41.654, "lng": -81.450, "tags": ["lake", "boats"],
     "blurb": "Eastlake runs along Lake Erie where the Chagrin River meets the lake, so "
              "a lot of Eastlake drivers also have a boat or a truck that tows one. "
              "We detail both — full details for the daily driver and boat detailing "
              "before or after the season."},
    {"slug": "painesville", "name": "Painesville", "county": "lake", "kind": "city", "zip": "44077",
     "lat": 41.724, "lng": -81.246, "tags": ["older"],
     "blurb": "Painesville is the Lake County seat, with a historic downtown square and "
              "Lake Erie College. It's about 9 miles from our Chardon base, well inside "
              "our standard service area — no travel fee."},
    {"slug": "painesville-township", "name": "Painesville Township", "county": "lake", "kind": "township", "zip": "44077",
     "lat": 41.765, "lng": -81.230, "tags": ["lake"],
     "blurb": "Painesville Township wraps around the city of Painesville and stretches "
              "toward the lake, a mix of established neighborhoods and newer "
              "subdivisions. Most driveways here are perfect for mobile detailing, and "
              "there's no travel fee."},
    {"slug": "kirtland", "name": "Kirtland", "county": "lake", "kind": "city", "zip": "44094",
     "lat": 41.629, "lng": -81.361, "tags": ["estate", "snowbelt"],
     "blurb": "Kirtland is wooded and hilly — home to the Holden Arboretum and Lake "
              "Metroparks Farmpark — which means sap, pollen and leaf stains on paint "
              "and a lot of tracked-in mud in winter. A full detail clears it out, and "
              "ceramic coating makes the next round easier to wash off."},
    {"slug": "kirtland-hills", "name": "Kirtland Hills", "county": "lake", "kind": "village", "zip": "44060",
     "lat": 41.641, "lng": -81.302, "tags": ["estate"],
     "blurb": "Kirtland Hills is a small village of large properties and long private "
              "drives. We can set up well back from the road — just point us to the "
              "nearest outlet. Collector and second vehicles here are a good fit for paint "
              "correction and ceramic coating."},
    {"slug": "waite-hill", "name": "Waite Hill", "county": "lake", "kind": "village", "zip": "44094",
     "lat": 41.616, "lng": -81.388, "tags": ["estate"],
     "blurb": "Waite Hill is one of the smallest and most private villages in Lake "
              "County, with large wooded lots above the Chagrin River valley. We detail "
              "on-site, so the car never has to leave the property."},
    {"slug": "concord-township", "name": "Concord Township", "county": "lake", "kind": "township", "zip": "44077",
     "lat": 41.670, "lng": -81.230, "tags": ["commuter"],
     "blurb": "Concord Township sits right between Chardon and Painesville along Route "
              "44, close to the I-90 interchange — one of the quickest trips we make. "
              "Its newer subdivisions and wide driveways make it ideal for mobile "
              "details and ceramic coating at home."},
    {"slug": "leroy-township", "name": "Leroy Township", "county": "lake", "kind": "township", "zip": "44077",
     "lat": 41.690, "lng": -81.120, "tags": ["rural", "snowbelt"],
     "blurb": "Leroy Township is the rural east side of Lake County along the Grand "
              "River valley. Trucks and farm vehicles here pick up mud, salt and "
              "everything in between — interior deep cleans and Fluid Film "
              "undercoating make the biggest difference."},
    {"slug": "madison", "name": "Madison", "county": "lake", "kind": "village and township", "zip": "44057",
     "lat": 41.771, "lng": -81.050, "tags": ["lake", "rural", "snowbelt"],
     "blurb": "Madison, village and township, covers the far east end of Lake County — "
              "nurseries, vineyards and Lake Erie beaches along Route 20. It's in our "
              "extended area, so Madison bookings are full details (or bigger), and "
              "winter cars can come to the shop."},
    {"slug": "perry", "name": "Perry", "county": "lake", "kind": "village and township", "zip": "44081",
     "lat": 41.760, "lng": -81.141, "tags": ["rural", "lake"],
     "blurb": "Perry is nursery country — growers and landscape trucks along Route 20 "
              "and the Lake Erie shore to the north. Work trucks and family SUVs here "
              "are a good fit for a full detail, with undercoating before winter."},
    {"slug": "north-perry", "name": "North Perry", "county": "lake", "kind": "village", "zip": "44081",
     "lat": 41.803, "lng": -81.137, "tags": ["lake"],
     "blurb": "North Perry is a small village right on Lake Erie. Lakefront wind and "
              "moisture are hard on paint and trim, so we recommend pairing a full "
              "detail with a sealant or ceramic coating."},
    {"slug": "fairport-harbor", "name": "Fairport Harbor", "county": "lake", "kind": "village", "zip": "44077",
     "lat": 41.750, "lng": -81.274, "tags": ["lake", "boats", "older"],
     "blurb": "Fairport Harbor sits at the mouth of the Grand River with its historic "
              "lighthouse and beach. Older streets mean smaller driveways — we can work "
              "curbside — and with the marinas nearby, we detail boats as well as cars."},
    {"slug": "grand-river", "name": "Grand River", "county": "lake", "kind": "village", "zip": "44045",
     "lat": 41.737, "lng": -81.283, "tags": ["boats", "lake"],
     "blurb": "Grand River is a small riverfront village of marinas and boat slips "
              "just upstream from Fairport Harbor. Along with car detailing, Grand "
              "River is a natural fit for our boat detailing before launch or at haul-out."},
    {"slug": "timberlake", "name": "Timberlake", "county": "lake", "kind": "village", "zip": "44095",
     "lat": 41.666, "lng": -81.442, "tags": ["lake"],
     "blurb": "Timberlake is a tiny village on the Lake Erie shore next to Eastlake. "
              "Lakefront parking means salt air and wind-blown grit — a clay "
              "decontamination and sealant brings back gloss that washing alone won't."},
    {"slug": "lakeline", "name": "Lakeline", "county": "lake", "kind": "village", "zip": "44095",
     "lat": 41.660, "lng": -81.452, "tags": ["lake"],
     "blurb": "Lakeline is one of Lake County's smallest villages, a few streets on the "
              "lake between Eastlake and Timberlake. It's close to our winter shop, so "
              "drop-off is easy when it's too cold to work outside."},

    # ── Geauga County ───────────────────────────────────────────────
    {"slug": "chardon", "name": "Chardon", "county": "geauga", "kind": "city", "zip": "44024",
     "lat": 41.581, "lng": -81.208, "tags": ["snowbelt"],
     "blurb": "Chardon is home base for Tony's Detailing. It's the Geauga County seat, "
              "home of the Chardon Square and the Maple Festival, and sits in the "
              "heart of the snowbelt — which means more salt on more cars than almost "
              "anywhere in Ohio. No travel fee anywhere in Chardon."},
    {"slug": "chardon-township", "name": "Chardon Township", "county": "geauga", "kind": "township", "zip": "44024",
     "lat": 41.610, "lng": -81.185, "tags": ["snowbelt", "rural"],
     "blurb": "Chardon Township surrounds the city on the north and east, with bigger "
              "lots, longer drives and plenty of trucks. It's minutes from our base, "
              "and snowbelt winters make Fluid Film undercoating well worth it here."},
    {"slug": "munson-township", "name": "Munson Township", "county": "geauga", "kind": "township", "zip": "44024",
     "lat": 41.545, "lng": -81.240, "tags": ["estate", "snowbelt"],
     "blurb": "Munson Township, just south and west of Chardon, is large wooded lots "
              "and long driveways. We come to you, and ceramic coating "
              "makes snowbelt winters much easier on paint."},
    {"slug": "hambden-township", "name": "Hambden Township", "county": "geauga", "kind": "township", "zip": "44024",
     "lat": 41.575, "lng": -81.125, "tags": ["rural", "snowbelt"],
     "blurb": "Hambden Township, east of Chardon, is quiet and rural — country roads, "
              "trucks and lots of winter salt. Interior deep cleans and undercoating "
              "make the biggest difference here."},
    {"slug": "chesterland", "name": "Chesterland (Chester Township)", "county": "geauga", "kind": "township", "zip": "44026",
     "lat": 41.522, "lng": -81.338, "tags": ["estate", "commuter"],
     "blurb": "Chesterland, in Chester Township, sits at the Route 306 and Route 322 "
              "crossroads in western Geauga. Wooded lots, longer drives and commuters "
              "heading west to Mayfield and Cleveland — full details and ceramic "
              "coatings are a natural fit."},
    {"slug": "russell-township", "name": "Russell Township (Novelty)", "county": "geauga", "kind": "township", "zip": "44072",
     "lat": 41.490, "lng": -81.255, "tags": ["estate"],
     "blurb": "Russell Township and Novelty are large-lot, wooded West Geauga country. "
              "Many homes have long private drives and multiple vehicles, which makes "
              "them a great fit for a multi-car visit with everything done on-site."},
    {"slug": "south-russell", "name": "South Russell", "county": "geauga", "kind": "village", "zip": "44022",
     "lat": 41.432, "lng": -81.360, "tags": ["estate"],
     "blurb": "South Russell is a residential village between Chagrin Falls and Russell "
              "Township. Quiet streets and good driveways make it easy to detail at "
              "home — interior, full detail or ceramic coating."},
    {"slug": "bainbridge-township", "name": "Bainbridge Township", "county": "geauga", "kind": "township", "zip": "44023",
     "lat": 41.390, "lng": -81.340, "tags": ["estate", "commuter"],
     "blurb": "Bainbridge Township, in the southwest corner of Geauga with a Chagrin "
              "Falls mailing address, has a lot of newer homes and newer vehicles. "
              "Ceramic coating and paint correction protect a nice car before Ohio "
              "winters get to it."},
    {"slug": "auburn-township", "name": "Auburn Township", "county": "geauga", "kind": "township", "zip": "44023",
     "lat": 41.380, "lng": -81.220, "tags": ["rural", "estate"],
     "blurb": "Auburn Township in southern Geauga mixes newer subdivisions with open "
              "country along Route 44. For family SUVs and trucks, a full detail with "
              "pet hair removal, plus undercoating, covers most needs."},
    {"slug": "newbury-township", "name": "Newbury Township", "county": "geauga", "kind": "township", "zip": "44065",
     "lat": 41.460, "lng": -81.220, "tags": ["rural", "snowbelt"],
     "blurb": "Newbury Township is central Geauga — Punderson State Park, lakes and "
              "country roads. It's about 8 miles from our base, so there's never a "
              "travel fee, and trucks and SUVs here are a great match for undercoating."},
    {"slug": "burton", "name": "Burton", "county": "geauga", "kind": "village and township", "zip": "44021",
     "lat": 41.471, "lng": -81.145, "tags": ["rural", "amish"],
     "blurb": "Burton is home to the Great Geauga County Fair and Century Village, and "
              "the surrounding township is farm and Amish country. We work on paved "
              "driveways or concrete pads; if you're on gravel, the car can come to us "
              "instead."},
    {"slug": "middlefield", "name": "Middlefield", "county": "geauga", "kind": "village and township", "zip": "44062",
     "lat": 41.462, "lng": -81.074, "tags": ["rural", "amish"],
     "blurb": "Middlefield is the center of Geauga County's Amish country, about 12 "
              "miles from our base. Country roads and long gravel drives are common, "
              "so drop-off is often easiest; trucks and work vehicles here "
              "are good candidates for Fluid Film undercoating."},
    {"slug": "claridon-township", "name": "Claridon Township", "county": "geauga", "kind": "township", "zip": "44033",
     "lat": 41.530, "lng": -81.120, "tags": ["rural", "snowbelt"],
     "blurb": "Claridon Township is just east of Chardon along Route 322 — one of the "
              "closest towns to our base. Rural roads and snowbelt winters make "
              "interior deep cleans and undercoating worth it."},
    {"slug": "huntsburg-township", "name": "Huntsburg Township", "county": "geauga", "kind": "township", "zip": "44046",
     "lat": 41.530, "lng": -81.050, "tags": ["rural", "amish", "snowbelt"],
     "blurb": "Huntsburg Township is rural eastern Geauga — farms, Amish neighbors and "
              "heavy lake-effect snow. Trucks and SUVs here take a beating from salt "
              "and dirt roads, so undercoating and full details are what we recommend."},
    {"slug": "montville-township", "name": "Montville Township", "county": "geauga", "kind": "township", "zip": "44064",
     "lat": 41.600, "lng": -81.050, "tags": ["rural", "snowbelt"],
     "blurb": "Montville Township in northeastern Geauga gets some of the heaviest "
              "lake-effect snow in the county. That means salt-caked underbodies and "
              "muddy floor mats — exactly what our undercoating and interior details fix."},
    {"slug": "thompson-township", "name": "Thompson Township", "county": "geauga", "kind": "township", "zip": "44086",
     "lat": 41.680, "lng": -81.050, "tags": ["rural", "snowbelt"],
     "blurb": "Thompson Township, home of Thompson Ledges Park, is the far northeast "
              "corner of Geauga and deep in the snowbelt. It's still inside our "
              "standard area, so there's no travel fee for Thompson."},
    {"slug": "parkman-township", "name": "Parkman Township", "county": "geauga", "kind": "township", "zip": "44080",
     "lat": 41.370, "lng": -81.070, "tags": ["rural", "amish"],
     "blurb": "Parkman Township is the rural southeast corner of Geauga County, just "
              "past our standard area. Parkman bookings are full details or bigger, "
              "and shop drop-off is an option."},
    {"slug": "troy-township", "name": "Troy Township", "county": "geauga", "kind": "township", "zip": "44021",
     "lat": 41.380, "lng": -81.150, "tags": ["rural", "amish"],
     "blurb": "Troy Township in southern Geauga is farmland and country roads. Work "
              "trucks and family vehicles here are a good fit for a full detail and, "
              "before winter, Fluid Film undercoating."},
    {"slug": "aquilla", "name": "Aquilla", "county": "geauga", "kind": "village", "zip": "44024",
     "lat": 41.548, "lng": -81.172, "tags": ["snowbelt"],
     "blurb": "Aquilla is a small village right next to Chardon, just a few minutes "
              "from our base — no travel fee and easy scheduling."},

    # ── Eastern Cuyahoga County ─────────────────────────────────────
    # These six already have hand-built pages at the same URLs.
    {"slug": "gates-mills", "name": "Gates Mills", "county": "cuyahoga", "kind": "village", "zip": "44040",
     "lat": 41.517, "lng": -81.403, "tags": ["estate"], "static": True},
    {"slug": "hunting-valley", "name": "Hunting Valley", "county": "cuyahoga", "kind": "village", "zip": "44022",
     "lat": 41.474, "lng": -81.408, "tags": ["estate"], "static": True},
    {"slug": "pepper-pike", "name": "Pepper Pike", "county": "cuyahoga", "kind": "city", "zip": "44124",
     "lat": 41.478, "lng": -81.464, "tags": ["estate"], "static": True},
    {"slug": "moreland-hills", "name": "Moreland Hills", "county": "cuyahoga", "kind": "village", "zip": "44022",
     "lat": 41.448, "lng": -81.428, "tags": ["estate"], "static": True},
    {"slug": "chagrin-falls", "name": "Chagrin Falls", "county": "cuyahoga", "kind": "village", "zip": "44022",
     "lat": 41.430, "lng": -81.391, "tags": ["older"], "static": True},
    {"slug": "bentleyville", "name": "Bentleyville", "county": "cuyahoga", "kind": "village", "zip": "44022",
     "lat": 41.415, "lng": -81.414, "tags": ["estate"], "static": True},

    {"slug": "orange", "name": "Orange", "county": "cuyahoga", "kind": "village", "zip": "44022",
     "lat": 41.441, "lng": -81.484, "tags": ["estate"],
     "blurb": "Orange Village is large residential lots with Pinecrest's shops and "
              "restaurants at its center. Ceramic coating or paint correction keeps a "
              "newer car looking new."},
    {"slug": "woodmere", "name": "Woodmere", "county": "cuyahoga", "kind": "village", "zip": "44122",
     "lat": 41.459, "lng": -81.479, "tags": ["commuter"],
     "blurb": "Woodmere is a small village along Chagrin Boulevard, home to the Eton "
              "shopping center. It's in our extended area — full details and up — and "
              "we can work at your home or office."},
    {"slug": "solon", "name": "Solon", "county": "cuyahoga", "kind": "city", "zip": "44139",
     "lat": 41.389, "lng": -81.441, "tags": ["commuter"],
     "blurb": "Solon is families, office parks and a lot of SUVs. It's in our extended "
              "area, so Solon bookings are full details or bigger — and multi-car "
              "visits make the most of the trip."},
    {"slug": "glenwillow", "name": "Glenwillow", "county": "cuyahoga", "kind": "village", "zip": "44139",
     "lat": 41.360, "lng": -81.473, "tags": ["commuter"],
     "blurb": "Glenwillow is a small village just south of Solon. It's in our extended "
              "area — full details and ceramic coating, at home or at work."},
    {"slug": "beachwood", "name": "Beachwood", "county": "cuyahoga", "kind": "city", "zip": "44122",
     "lat": 41.465, "lng": -81.509, "tags": ["commuter", "estate"],
     "blurb": "Beachwood, home of Beachwood Place and a lot of office parks, is one of "
              "the busiest suburbs we serve. We can detail at your office while you "
              "work — full details, ceramic coating and paint correction."},
    {"slug": "mayfield-heights", "name": "Mayfield Heights", "county": "cuyahoga", "kind": "city", "zip": "44124",
     "lat": 41.519, "lng": -81.458, "tags": ["commuter"],
     "blurb": "Mayfield Heights sits along Mayfield Road (Route 322) and I-271, about "
              "14 miles from our base and inside our standard area. Commuter cars here "
              "collect brake dust and salt fast — a full detail resets them."},
    {"slug": "mayfield-village", "name": "Mayfield Village", "county": "cuyahoga", "kind": "village", "zip": "44143",
     "lat": 41.552, "lng": -81.439, "tags": ["commuter", "estate"],
     "blurb": "Mayfield Village, home to Progressive's headquarters and part of the "
              "North Chagrin Reservation, is inside our standard area. We detail at "
              "homes and workplaces across the village."},
    {"slug": "lyndhurst", "name": "Lyndhurst", "county": "cuyahoga", "kind": "city", "zip": "44124",
     "lat": 41.520, "lng": -81.489, "tags": ["commuter"],
     "blurb": "Lyndhurst, home of Legacy Village, is a residential suburb with good "
              "driveways for mobile detailing. It's inside our standard area — no "
              "travel fee."},
    {"slug": "highland-heights", "name": "Highland Heights", "county": "cuyahoga", "kind": "city", "zip": "44143",
     "lat": 41.552, "lng": -81.478, "tags": ["commuter"],
     "blurb": "Highland Heights is a quiet residential city off I-271 and Wilson Mills "
              "Road, inside our standard area — no travel fee."},
    {"slug": "richmond-heights", "name": "Richmond Heights", "county": "cuyahoga", "kind": "city", "zip": "44143",
     "lat": 41.553, "lng": -81.510, "tags": ["commuter"],
     "blurb": "Richmond Heights, home of the Cuyahoga County Airport, sits between "
              "Highland Heights and Euclid, inside our standard area — no travel fee."},
    {"slug": "euclid", "name": "Euclid", "county": "cuyahoga", "kind": "city", "zip": "44123",
     "lat": 41.593, "lng": -81.527, "tags": ["lake", "commuter", "older"],
     "blurb": "Euclid stretches along Lake Erie and I-90 right next to Wickliffe, close "
              "to our winter shop. One of our Euclid customers said her car looked brand new all over again."},
    {"slug": "south-euclid", "name": "South Euclid", "county": "cuyahoga", "kind": "city", "zip": "44121",
     "lat": 41.523, "lng": -81.518, "tags": ["older", "commuter"],
     "blurb": "South Euclid is established neighborhoods and older homes, many with "
              "shorter driveways — we can work curbside. It's in our extended area, so "
              "bookings are full details or bigger."},
    {"slug": "cleveland-heights", "name": "Cleveland Heights", "county": "cuyahoga", "kind": "city", "zip": "44118",
     "lat": 41.520, "lng": -81.556, "tags": ["older"],
     "blurb": "Cleveland Heights is older homes, tight driveways and a lot of street "
              "parking. We can often work curbside, and the "
              "Heights is in our extended area — full details and up."},
    {"slug": "university-heights", "name": "University Heights", "county": "cuyahoga", "kind": "city", "zip": "44118",
     "lat": 41.498, "lng": -81.537, "tags": ["older"],
     "blurb": "University Heights, home of John Carroll University, is in our extended "
              "area. We detail at homes and can work curbside where driveways are short."},
    {"slug": "shaker-heights", "name": "Shaker Heights", "county": "cuyahoga", "kind": "city", "zip": "44120",
     "lat": 41.474, "lng": -81.537, "tags": ["older", "estate"],
     "blurb": "Shaker Heights has some of the most beautiful older homes on the east "
              "side. It's at the edge of our extended area; ceramic coating and paint "
              "correction are a good fit for cars worth protecting."},
]

TOWN_BY_SLUG = {t["slug"]: t for t in TOWNS}


def miles(t):
    return ZIP_MILES.get(t["zip"])


def tier(t):
    m = miles(t)
    if m is None:
        return "outside"
    if m <= STANDARD_MI:
        return "standard"
    if m <= EXTENDED_MI:
        return "extended"
    return "outside"


def _dist(a, b):
    """Straight-line miles between two towns' approximate centres."""
    r = 3958.8
    la1, la2 = math.radians(a["lat"]), math.radians(b["lat"])
    dla = la2 - la1
    dlo = math.radians(b["lng"] - a["lng"])
    h = math.sin(dla / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin(dlo / 2) ** 2
    return 2 * r * math.asin(math.sqrt(h))


def nearby(t, n=6):
    others = [o for o in TOWNS if o["slug"] != t["slug"]]
    return sorted(others, key=lambda o: _dist(t, o))[:n]


def towns_in(county):
    return sorted((t for t in TOWNS if t["county"] == county), key=lambda t: t["name"])


def page_towns():
    """Towns that get a templated page (the hand-built six are served as files)."""
    return [t for t in TOWNS if not t.get("static")]


def shop_line():
    if not SHOP["street"]:
        return ""
    return f'{SHOP["street"]}, {SHOP["city"]}, OH {SHOP["zip"]}'


def town_faqs(t, prices):
    """Per-town Q&A. Answers come from the town's real distance and tier."""
    name = t["name"].split(" (")[0]
    m = miles(t)
    tr = tier(t)
    shop = shop_line()
    drop = (f" You can also drop your car off at our shop at {shop}." if shop
            else " In the coldest months we work out of our shop — ask about drop-off when you book.")
    if tr == "standard":
        q1 = (f"Do you offer mobile car detailing in {name}, OH?",
              f"Yes. {name} is about {m:.0f} miles from our Chardon base, inside our "
              f"standard service area, so there's no travel fee, and we detail right "
              f"in your driveway.{drop}")
    else:
        q1 = (f"Do you offer mobile car detailing in {name}, OH?",
              f"Yes. {name} is about {m:.0f} miles from our Chardon base, in our "
              f"extended service area: the minimum service is a Full Detail and "
              f"there's a $15–$25 travel fee.{drop}")
    q2 = (f"How much does car detailing cost in {name}?",
          f"An Interior Detail starts at {prices['interior']}, a Full Detail (inside "
          f"and out) at {prices['full']}, and ceramic coating at {prices['ceramic']}. "
          f"SUVs and trucks are priced by size, and your final price is confirmed "
          f"before any work starts.")
    faqs = [q1, q2]
    tags = t.get("tags", [])
    if "snowbelt" in tags or "rural" in tags:
        faqs.append((f"Should I get my vehicle undercoated in {name}?",
                     "If you keep your vehicle through Ohio winters, yes. Fluid Film "
                     "undercoating keeps road salt and moisture off the frame, brake "
                     "lines and underbody. Best done before the salt season and once a "
                     "year after that."))
    if "lake" in tags:
        faqs.append((f"Does living near Lake Erie affect my car's paint?",
                     "Lakefront moisture, wind-blown grit and winter road salt all wear "
                     "paint down faster. A clay decontamination and sealant, or a "
                     "ceramic coating, keeps contaminants from bonding to the clear coat."))
    if "rural" in tags or "amish" in tags:
        faqs.append(("Can you detail on a gravel driveway?",
                     "We work on paved driveways or concrete pads, since mud and gravel "
                     "get into the equipment and back onto the car. If you're on gravel, "
                     "drop the car off with us instead."))
    if "boats" in tags:
        faqs.append((f"Do you detail boats in {name}?",
                     "Yes — we offer boat detailing as well as cars, trucks and RVs. "
                     "Get a quote with your boat's length and condition."))
    if "older" in tags:
        faqs.append(("What if I don't have a driveway?",
                     "We can often work curbside as long as there's an outlet within reach. "
                     "If parking is tight, a shop drop-off works too."))
    return faqs
