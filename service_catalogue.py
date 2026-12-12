"""Manually checked Urban Company Delhi NCR public catalogue snapshot."""

from dataclasses import dataclass


ROOT = "https://www.urbancompany.com"
HOME = f"{ROOT}/delhi-ncr"
SOURCES = {
    "bath": f"{ROOT}/delhi-ncr-professional-cleaning-services",
    "kitchen": f"{ROOT}/delhi-ncr-professional-kitchen-cleaning",
    "home": f"{ROOT}/delhi-ncr-professional-home-cleaning",
    "spa_w": f"{ROOT}/delhi-ncr-spa-at-home",
    "spa_m": f"{ROOT}/delhi-ncr-massage-for-men-luxe",
    "salon_m": f"{ROOT}/delhi-ncr-mens-grooming",
    "salon_w": f"{ROOT}/delhi-ncr-women-hair-services",
    "ac": f"{ROOT}/delhi-ncr-ac-service-repair/",
    "washer": f"{ROOT}/delhi-ncr-washing-machine-repair",
    "fridge": f"{ROOT}/delhi-ncr-refrigerator-repair",
    "plumber": f"{ROOT}/delhi-ncr-plumbers",
    "electrician": f"{ROOT}/delhi-ncr-electricians",
    "carpenter": f"{ROOT}/delhi-ncr-carpenters",
    "pest": f"{ROOT}/delhi-ncr-pest-control",
    "overview": HOME,
}


@dataclass(frozen=True)
class Offer:
    topic: str
    name: str
    charge: int
    minutes: int | None
    scope: str
    check: str
    source: str
    basis: str = "Starts at"
    catalogue: str = ""
    extra: str = ""
    variant: str = ""


# Catalogue names identify products as listed. Descriptions paraphrase the
# inclusion or explicitly identify details the public listing does not supply.
OFFERS = (
    Offer("Shoulder massage", "Head, neck & shoulder massage", 649, 20,
          "Focused massage for the head, neck and shoulders.",
          "Listed under add-ons. The ₹649 is the add-on charge. Check whether a base session is required.",
          "spa_m", "Add-on charge", "Massage for Men Royale", "Add-on"),
    Offer("Shoulder massage", "Head & shoulder massage", 459, 20,
          "A focused, medium-pressure massage for the head, neck and shoulders.",
          "Listed under add-ons. The ₹459 is the add-on charge. Check whether a base session is required.",
          "spa_w", "Add-on charge", "Spa for Women", "Add-on"),
    Offer("Shoulder massage", "Swedish with head & shoulder massage", 1769, 80,
          "A 60-minute Swedish session plus 20 minutes for the head and shoulders.",
          "This bundle includes a full session beyond the targeted massage.",
          "spa_w", "Listed charge", "Spa for Women", "Bundle"),
    Offer("Shoulder massage", "Deep tissue with head, neck, shoulder & foot reflexology", 3197, 110,
          "Deep-tissue session with head, neck, shoulder and foot work.",
          "This bundle includes a full session and foot work beyond the targeted massage.",
          "spa_m", "Listed charge", "Massage for Men Royale", "Bundle"),
    Offer("Relaxation massage", "Sublime Swedish massage", 1619, 60,
          "Swedish massage for general relaxation.",
          "Check the available therapist and pressure options in the official catalogue.",
          "spa_m", catalogue="Massage for Men Royale"),
    Offer("Relaxation massage", "Stress relief Swedish massage", 1319, 60,
          "A full-length Swedish massage session.",
          "Check the available therapist and pressure options in the official catalogue.",
          "overview", catalogue="Spa for Women"),
    Offer("Haircut", "Haircut for men", 259, 30,
          "Haircut and basic styling.", "Beard work is listed separately.",
          "salon_m", "Listed charge", "Salon for Men"),
    Offer("Haircut", "Haircut for women", 549, 45,
          "Haircut from the Hair Studio catalogue.", "The listing excludes blow-dry.",
          "salon_w", "Listed charge", "Hair Studio for Women"),
    Offer("Haircut", "Hair trim", 449, 20,
          "A small trim for split ends.", "The listing excludes blow-dry.",
          "salon_w", "Listed charge", "Hair Studio for Women", variant="Trim"),
    Offer("Beard styling", "Beard trimming & styling", 199, 25,
          "Beard trimming and shaping.", "Haircut is listed separately.",
          "salon_m", "Listed charge", "Salon for Men"),
    Offer("Deep bathroom cleaning", "Intense bathroom cleaning", 549, 60,
          "Machine scrubbing of bathroom tiles and floor.",
          "The listing excludes Italian marble and commercial bathrooms.", "bath"),
    Offer("Move-in bathroom cleaning", "Move-in bathroom cleaning", 629, 90,
          "Extra machine scrubbing for a new or unused bathroom.",
          "Confirm floor material and inclusions on the listing.", "bath"),
    Offer("Kitchen surfaces", "Cabinets, tiles & sink cleaning", 649, 105,
          "Cleans cabinet surfaces, counters, sink and tiles, including greasy buildup.",
          "Check appliance coverage separately if needed.", "kitchen"),
    Offer("Kitchen chimney", "Regular chimney cleaning", 399, 45,
          "Steam cleaning for the chimney exterior, mesh and filter.",
          "Motor work, repairs and automatic chimney cleaning are excluded.", "kitchen"),
    Offer("Chimney and stove", "Regular chimney & stove cleaning", 548, 85,
          "Chimney mesh and filter, plus stovetop and burners.",
          "Motor work, repairs and automatic chimney cleaning are excluded.", "kitchen"),
    Offer("Whole kitchen", "Complete kitchen cleaning", 999, 150,
          "Steam cleaning of kitchen surfaces and objects.",
          "Check the exact cabinet and appliance coverage before choosing.", "kitchen"),
    Offer("Full apartment", "Furnished apartment - Home deep cleaning", 3899, 225,
          "Cleaning across rooms, kitchen, bathrooms and balcony.",
          "Check size and exclusions on the official listing.",
          "home", variant="Furnished"),
    Offer("Full apartment", "Unfurnished apartment - Home deep cleaning", 3599, 180,
          "Deep cleaning across an empty apartment.",
          "Check size and exclusions on the official listing.",
          "home", variant="Unfurnished"),
    Offer("AC maintenance", "Foam-jet AC service", 625, None,
          "Routine foam and jet cleaning for split or window ACs.",
          "Choose your unit and service variant on the official listing for timing and current charges.", "ac"),
    Offer("AC diagnosis", "AC repair", 315, 150,
          "A check-up to identify the AC fault before repair.",
          "Starting charge and duration come from the Delhi NCR listing. Confirm the repair quote and parts separately.",
          "overview"),
    Offer("Washing machine check-up", "Washing machine check-up", 199, 60,
          "Inspection to identify the fault.", "Repairs and replacement parts are quoted separately.", "washer"),
    Offer("Washing machine cleaning", "Washing machine jet service", 1199, 90,
          "Routine jet cleaning for supported top-load and front-load machines.",
          "The listing excludes Bosch and Siemens.", "washer"),
    Offer("Refrigerator check-up", "Refrigerator check-up", 199, 60,
          "A visit to inspect a refrigerator fault.", "The final repair charge depends on diagnosis and parts.", "fridge"),
    Offer("Basin blockage", "Wash basin blockage removal", 199, 30,
          "Removal of a wash basin blockage.", "Confirm scope for a blockage farther down the pipe.",
          "plumber", "Listed charge"),
    Offer("Basin leak", "Wash basin leakage repair", 99, None,
          "Inspection and repair of common wash basin leaks.",
          "The listing has several variants. Confirm time, parts and current charges for yours.", "plumber"),
    Offer("Switch or socket", "Combo for switches & sockets", 89, 30,
          "An electrician visit for switch or socket work.",
          "Confirm the number and type of fittings and any material charges.", "electrician"),
    Offer("Door repair", "Door repair", 99, None,
          "Carpentry for a wooden door. The catalogue offers multiple repair variants.",
          "Choose the matching fault to check labour, materials and duration.", "carpenter"),
    Offer("Cockroach treatment", "Kitchen/Bathroom pest control (excludes utensil removal)", 1099, 60,
          "Cockroach treatment for kitchen and bathroom. Clear utensils yourself.",
          "Confirm location and any preparation requirements on the listing.", "pest"),
    Offer("Cockroach treatment", "Kitchen/Bathroom pest control (includes utensil removal)", 1399, 90,
          "Cockroach treatment, with utensil removal by the professional.",
          "The extra scope is optional.", "pest", extra="Bundle"),
)
