"""
Appointment form (/appointment): content and rules.

The page is unlisted: Tony texts the link once a job is confirmed. Nothing on
the site links to it, it is noindex, and it stays out of the sitemap,
robots.txt and llms.txt.

Edit packages, add-ons, questions and terms here. Bump TERMS_VERSION whenever
the wording of TERMS changes; it is saved with every signed form.
"""

import base64
import binascii
import re

TERMS_VERSION = "2026-12-25"
CANCEL_HOURS = 48

_INTERIOR = [
    "Full vacuum: seats, floors, trunk",
    "Surface and console wipe-down",
    "Interior glass",
    "Vent brush cleaning",
    "Interior spray and deodorize",
]
_CERAMIC = [
    "Exterior hand wash and foam bath",
    "Bug splatter removal",
    "Clay bar service on the paint",
    "Wheels and rims deep cleaned",
    "Alcohol wipe-down before coating",
    "Single-stage enhancement polish (lifts light swirls)",
    "Free follow-up wash one week later",
]
_INTERIOR_EXTRA = "Heavy pet hair, deep staining, smoke or strong odors (extra charge, confirmed on arrival)"
_INTERIOR_NOT = [
    "Cleaning, fastening or installing child car seats",
    "Hidden compartments, or any compartment with things left in it",
]
_CERAMIC_NOT = [
    "Multi-stage paint correction or deep scratch removal",
    "Wheel face and glass coating (add-ons below)",
    "Rock chips, rust, dents or touch-up paint",
]

# asks: which condition questions show for this package.
# where: "either" (customer's place or the shop) or "shop" (drop-off only).
SERVICES = {
    "full-detail": {
        "name": "Full Detail", "icon": "car-front", "where": "either",
        "asks": ("interior", "exterior"),
        "included": ["Full exterior wash, wheels and glass"] + _INTERIOR
        + ["Wax protection coat", "Walk-around with you when we finish"],
        "not_included": [
            _INTERIOR_EXTRA,
            *_INTERIOR_NOT,
            "Clay and iron decontamination (add-on)",
            "Paint correction or scratch removal",
            "Engine bay cleaning",
        ],
        "addons": ["clay", "leather", "odor", "plastic", "headlight"],
    },
    "interior-detailing": {
        "name": "Interior Detail", "icon": "armchair", "where": "either",
        "asks": ("interior",),
        "included": _INTERIOR,
        "not_included": [
            _INTERIOR_EXTRA,
            *_INTERIOR_NOT,
            "Any exterior washing or wax",
            "Repairs to rips, burns or worn material",
        ],
        "addons": ["leather", "odor", "plastic", "headlight"],
    },
    "wash-n-wax": {
        "name": "Wash n' Wax", "icon": "droplets", "where": "either",
        "asks": ("exterior",),
        "included": [
            "Foam wash, rinse and hand dry",
            "Professional wax and sealant finish",
            "Tire shine and wheel clean",
            "Exterior window and trim wipe",
        ],
        "not_included": [
            "Any interior cleaning",
            "Clay and iron decontamination (add-on)",
            "Paint correction or scratch removal",
        ],
        "addons": ["clay", "headlight"],
    },
    "ceramic-3-year": {
        "name": "Ceramic Coating (3-Year)", "icon": "gem", "where": "either",
        "asks": ("exterior", "paint"),
        "included": _CERAMIC + ["3-year rated ceramic coating"],
        "not_included": _CERAMIC_NOT,
        "addons": ["wheel3", "glass3"],
    },
    "ceramic-5-year": {
        "name": "Ceramic Coating (Elite 5-Year)", "icon": "gem", "where": "either",
        "asks": ("exterior", "paint"),
        "included": _CERAMIC + ["5-year ceramic coating"],
        "not_included": _CERAMIC_NOT,
        "addons": ["wheel5", "glass5"],
    },
    "paint-correction": {
        "name": "Paint Correction", "icon": "sun", "where": "either",
        "asks": ("exterior", "paint"),
        "included": [
            "Paint inspection first",
            "One-step or multi-step polish, whichever you were quoted",
            "Price approved by you before work begins",
        ],
        "not_included": [
            "Scratches that go through the clear coat",
            "Rust, rock chips, dents or repainting",
            "Interior cleaning",
        ],
        "addons": [],
    },
    "maintenance": {
        "name": "Maintenance Visit", "icon": "calendar-check", "where": "either",
        "asks": ("interior", "exterior"),
        "included": [
            "Exterior wash and dry",
            "Interior vacuum and mat cleaning",
            "Dry wipe-down of surfaces",
            "Glass",
        ],
        "not_included": [
            "Extraction or stain treatment",
            "Pet hair removal or odor treatment",
            *_INTERIOR_NOT,
            "Clay bar",
            "Anything needing deeper work is quoted as its own detail",
        ],
        "addons": [],
    },
    "headlight-restoration": {
        "name": "Headlight Restoration", "icon": "lightbulb", "where": "either",
        "asks": (),
        "included": ["Yellowing and haze removed from both lenses"],
        "not_included": [
            "Cracks, or moisture inside the lens",
            "Bulb replacement",
            "Any washing or interior cleaning",
        ],
        "addons": [],
    },
    "undercoating": {
        "name": "Fluid Film Undercoating", "icon": "shield-check", "where": "shop",
        "asks": ("under",),
        "included": [
            "Underbody rinse before application",
            "Fluid Film on frame, floor pans and suspension",
            "Brake and fuel lines, inner seams and rockers",
            "Done on a lift for full coverage",
        ],
        "not_included": [
            "Repairing or removing rust that's already there",
            "Exterior detailing or interior cleaning",
        ],
        "addons": [],
    },
}

# price: key in app.ADDON_PRICES, or "clay" for app.CLAY_PRICES (by size).
ADDONS = {
    "clay": {"name": "Clay & Iron Decontamination", "price": "clay",
             "note": "Pulls embedded grime and iron off the paint"},
    "leather": {"name": "Leather Conditioning", "price": "Leather Conditioning",
                "note": "Cleans, softens and protects leather"},
    "odor": {"name": "Odor Eliminator", "text": "$40–$75",
             "note": "Smoke, pet and musty odors, priced by severity"},
    "plastic": {"name": "Plastic UV Protectant", "price": "Plastic UV Protectant & Conditioner",
                "note": "Restores and protects dash, doors and trim"},
    "headlight": {"name": "Headlight Restoration", "price": "Headlight Restoration", "from": True,
                  "note": "Clears foggy, yellowed lenses"},
    "wheel3": {"name": "Wheel Face & Trim Coating", "price": "Wheel Face Coating (3-Year)",
               "note": "Ceramic on wheel faces and trim"},
    "glass3": {"name": "Glass Coating", "price": "Glass & Trim Coating (3-Year)",
               "note": "Windshield wears faster because of the wipers"},
    "wheel5": {"name": "Wheel Face & Trim Coating", "price": "Wheel Face Coating (5-Year)",
               "note": "Ceramic on wheel faces and trim"},
    "glass5": {"name": "Glass Coating", "price": "Glass & Trim Coating (5-Year)",
               "note": "Windshield wears faster because of the wipers"},
}

SIZE_SLUGS = {"sedan": "Sedan", "suv": "SUV/Crossover", "truck": "Truck",
              "large": "Large SUV/Minivan"}

PLACES = ("My home or work", "Dropping off at the shop")
PARKING = ("Driveway", "Garage", "Parking lot", "Street")
YES_NO = ("Yes", "No", "Not sure")

# Condition questions, by the "asks" key that makes them show.
QUESTIONS = {
    "interior": ("interior_condition", "Inside: anything we should know about?",
                 ("Pet hair", "Stains", "Smoke or strong odor", "Lots of dirt or sand",
                  "Rips or damage", "Normal wear only")),
    "exterior": ("exterior_condition", "Outside: anything we should know about?",
                 ("Tar, sap or bugs", "Scratches or swirls", "Rust", "Peeling clear coat",
                  "Dents or chips", "Normal wear only")),
    "paint": ("paint_history", "Has the paint had any of these?",
              ("Ceramic coating", "Protective film or wrap", "Repainted panels",
               "None of these", "Not sure")),
    "under": ("under_condition", "Underneath: anything you know about?",
              ("Heavy rust", "Fluid leaks", "Undercoated before", "None of these", "Not sure")),
}
HAZARD_NONE = "None of these"
HAZARDS = ("Mold", "Mildew", "Vomit", "Urine", "Feces", "Blood",
           "Semen or other bodily fluids", "Other hazard", "Not sure", HAZARD_NONE)

TERMS = [
    ("Cancellations",
     f"Cancellations must be made at least {CANCEL_HOURS} hours before your appointment. "
     "Call or text (216) 903-4783."),
    ("Your price",
     "We look over the vehicle before we start. Quotes assume normal wear, so heavy pet hair, "
     "deep stains, odors or a lot of debris can add to the price. We tell you the price "
     "before that work begins."),
    ("Mold, bodily fluids and other hazards",
     "If we find mold, mildew, vomit, urine, feces, blood, semen or anything else biohazardous, "
     "we reserve the right to raise the price, including at the first inspection. This applies "
     "even if we already agreed on a price, and even if you told us some of it was there. "
     "We'll give you the new price before we work on it."),
    ("Deposits",
     "If you paid a deposit and we arrive to find mold, bodily fluids or another hazard you "
     "didn't tell us about, and it isn't something we can take care of, we may keep the deposit "
     "and leave without doing the job."),
    ("Empty your vehicle first",
     "Please take everything out of the vehicle before your appointment, including the glove box, "
     "console, door pockets, trunk and any hidden compartments. For safety reasons, we won't open "
     "hidden compartments, and we won't clean out any compartment that still has things in it."),
    ("Child car seats",
     "Please take car seats out before we start. Cleaning them is not included, and because of "
     "liability we won't fasten, install or adjust them. Putting them back in safely is up to you."),
    ("Staying clear of the work area",
     "Once we start, we ask that you, your family and pets stay away from the vehicle until "
     "we're done. We use chemicals, power tools and other equipment that can hurt someone "
     "standing nearby, and staying focused keeps your job on schedule."),
    ("What detailing can't fix",
     "Some stains and odors are permanent. Rust, deep scratches, peeling clear coat, salt damage "
     "and worn material need repair work, not detailing. We'll tell you what's realistic."),
]

# Photos are shrunk in the browser first. Vercel rejects bodies over 4.5 MB.
MAX_PHOTOS = 6
MAX_PHOTO_BYTES = 700_000


def _pick(form, name, allowed):
    value = (form.get(name) or "").strip()
    return value if value in allowed else ""


def _text(form, name, limit):
    return (form.get(name) or "").strip()[:limit]


def read_photos(form):
    """Decode the base64 JPEGs the page sends. Anything else is dropped."""
    photos = []
    for raw in form.getlist("photos")[:MAX_PHOTOS]:
        data = raw.split(",", 1)[-1]
        if len(data) > MAX_PHOTO_BYTES * 4 // 3 + 4:
            continue
        try:
            blob = base64.b64decode(data, validate=True)
        except (binascii.Error, ValueError):
            continue
        if blob[:3] == b"\xff\xd8\xff":
            photos.append(base64.b64encode(blob).decode())
    return photos


def parse(form, vehicle_types):
    """Validate a submission. Returns (record, errors)."""
    errors = {}
    slug = form.get("service") or ""
    svc = SERVICES.get(slug)
    if not svc:
        return None, {"service": "Please choose your package."}

    phone = re.sub(r"\D", "", form.get("phone") or "")
    if len(phone) == 11 and phone.startswith("1"):
        phone = phone[1:]
    shop = svc["where"] == "shop" or form.get("place") == PLACES[1]

    rec = {
        "service": svc["name"],
        "addon_keys": [a for a in svc["addons"] if a in form.getlist("addons")],
        "name": _text(form, "name", 100),
        "phone": phone,
        "email": _text(form, "email", 120),
        "date": _text(form, "date", 10),
        "vehicle": _text(form, "vehicle", 120),
        "size": _pick(form, "size", vehicle_types),
        "place": PLACES[1] if shop else _pick(form, "place", PLACES),
        "address": "" if shop else _text(form, "address", 200),
        "parking": "" if shop else _pick(form, "parking", PARKING),
        "water": "" if shop else _pick(form, "water", YES_NO),
        "power": "" if shop else _pick(form, "power", YES_NO),
        "access": "" if shop else _text(form, "access", 500),
        "hazards": [h for h in form.getlist("hazards") if h in HAZARDS],
        "hazard_notes": _text(form, "hazard_notes", 800),
        "notes": _text(form, "notes", 1500),
        "signature": _text(form, "signature", 100),
        "terms_version": TERMS_VERSION,
        "photos": read_photos(form),
    }
    for key, (field, _label, options) in QUESTIONS.items():
        rec[field] = ([v for v in form.getlist(field) if v in options]
                      if key in svc["asks"] else [])
    if len(rec["hazards"]) > 1 and HAZARD_NONE in rec["hazards"]:
        rec["hazards"].remove(HAZARD_NONE)
    if rec["hazards"] == [HAZARD_NONE]:
        rec["hazard_notes"] = ""

    if not rec["name"]:
        errors["name"] = "Please enter your name."
    if len(phone) != 10:
        errors["phone"] = "Please enter a 10-digit phone number."
    if rec["email"] and not re.match(r"^[^@\s]+@[^@\s]+\.[A-Za-z]{2,}$", rec["email"]):
        errors["email"] = "Please enter a valid email address."
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", rec["date"]):
        errors["date"] = "Please enter your appointment date."
    if not rec["vehicle"]:
        errors["vehicle"] = "Please enter your vehicle."
    if not rec["size"]:
        errors["size"] = "Please choose a size."
    if not rec["place"]:
        errors["place"] = "Please choose where the job is."
    elif not shop and not rec["address"]:
        errors["address"] = "Please enter the address."
    if not rec["hazards"]:
        errors["hazards"] = "Please choose at least one."
    if form.get("agree") != "yes":
        errors["agree"] = "Please agree to the terms."
    if not rec["signature"]:
        errors["signature"] = "Please type your full name."
    return rec, errors
