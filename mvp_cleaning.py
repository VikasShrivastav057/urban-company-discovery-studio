"""Source-grounded cleaning guidance for the independent NextLeap prototype."""

from collections import Counter
from dataclasses import dataclass
from math import sqrt
import re


CATALOGUE = {
    "Bathroom": "https://www.urbancompany.com/delhi-ncr-professional-cleaning-services",
    "Kitchen": "https://www.urbancompany.com/delhi-ncr-professional-kitchen-cleaning",
    "Full apartment": "https://www.urbancompany.com/delhi-ncr-professional-home-cleaning",
}

# Short training examples for a local, supervised text classifier. Confirm the
# inferred area before matching a package. The model cannot create catalogue entries.
EXAMPLES = {
    "Bathroom": [
        "bathroom toilet shower washroom limescale soap scum",
        "bathroom wall tiles hard water stains toilet grime",
        "scrub a dirty shower and clean the toilet",
        "bathroom move in unused washroom floor tiles",
        "toilet commode washroom tap white mineral deposits",
    ],
    "Kitchen": [
        "kitchen oily sticky cabinets counter slab backsplash",
        "grease on the kitchen tiles and greasy cupboard doors",
        "kitchen chimney exhaust hood greasy filter mesh",
        "clean the gas stove burner and kitchen chimney",
        "sink and counter kitchen cooking oil stains",
    ],
    "Full apartment": [
        "deep clean my entire apartment whole home all rooms",
        "furnished flat full house clean rooms kitchen bathrooms balcony",
        "moving into an empty vacant unfurnished flat clean everything",
        "whole apartment furnished 2bhk move out all rooms",
        "full home clean every room after moving out of my flat",
    ],
}


def terms(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return Counter(word for word in words if len(word) > 2)


def normalize(vector):
    length = sqrt(sum(count * count for count in vector.values()))
    return {word: count / length for word, count in vector.items()} if length else {}


PROFILES = {
    area: [normalize(terms(example)) for example in examples]
    for area, examples in EXAMPLES.items()
}


def infer_area(description):
    """Nearest-example cosine classifier with an abstention margin."""
    query = normalize(terms(description))
    scores = sorted(
        (
            (max(sum(weight * sample.get(word, 0) for word, weight in query.items())
                 for sample in profile), area)
            for area, profile in PROFILES.items()
        ),
        reverse=True,
    )
    best, area = scores[0]
    return area if best >= 0.28 and best - scores[1][0] >= 0.09 else None


@dataclass(frozen=True)
class Package:
    name: str
    scope: str
    check: str
    starting_price: int


PACKAGES = {
    ("Bathroom", "Stains or buildup"): Package(
        "Intense bathroom cleaning", "Machine scrubbing for the floor and tiles.",
        "The listing excludes Italian marble floors and commercial bathrooms.", 549
    ),
    ("Bathroom", "Move-in or unused bathroom"): Package(
        "Move-in bathroom cleaning", "Additional machine scrubbing of the floor and tiles.",
        "Designed for a new or unused bathroom. Check the floor material before booking.", 629
    ),
    ("Kitchen", "Cabinets, tiles and sink"): Package(
        "Cabinets, tiles & sink cleaning", "Deep cleaning of cabinets and surfaces such as tiles, slab and sink.",
        "Check appliance coverage separately if that is part of the job.", 649
    ),
    ("Kitchen", "Chimney only"): Package(
        "Regular chimney cleaning", "Steam cleaning of the exterior, mesh and filter.",
        "Motor cleaning, repair and automatic chimney cleaning are excluded.", 399
    ),
    ("Kitchen", "Chimney and stove"): Package(
        "Regular chimney & stove cleaning", "Cleaning for stovetop, burners, chimney mesh and filter.",
        "Motor cleaning, repair and automatic chimney cleaning are excluded.", 548
    ),
    ("Kitchen", "Whole kitchen"): Package(
        "Complete kitchen cleaning", "Steam cleaning of kitchen objects and surfaces.",
        "Confirm exact appliance and internal cabinet coverage on the live listing.", 999
    ),
    ("Full apartment", "Furnished apartment"): Package(
        "Furnished apartment - Home deep cleaning", "Cleaning across rooms, kitchen, bathrooms and balcony.",
        "This package covers apartments. Confirm specialist items and any surface limitations.", 3899
    ),
    ("Full apartment", "Unfurnished apartment"): Package(
        "Unfurnished apartment - Home deep cleaning", "Cleaning across rooms, kitchen, bathrooms and balcony.",
        "This package covers vacant apartments. Confirm specialist items and any surface limitations.", 3599
    ),
}

OTHER_AREAS = ("More than one area / another job", "No professional cleaning needed")
OTHER_NEEDS = ("Just routine upkeep", "Something else / still unsure")
BATHROOM_GUARD = ("Standard household bathroom with a non-marble floor",
                  "Marble, commercial space or unsure")

OUT_OF_SCOPE = re.compile(
    r"\b(leak(?:ing|s)?|seepage|repair(?:s)?|plumber|plumbing|broken|blocked|clog(?:ged)?|mould|mold|pest|"
    r"infestation|cockroach(?:es)?|hazardous|italian marble|commercial bathroom|bungalow|duplex)\b",
    re.IGNORECASE,
)
NO_NEED = re.compile(
    r"\b(?:no (?:professional )?(?:cleaning|service) needed|nothing to clean|already clean(?:ed)?|"
    r"(?:do not|don't|dont) need (?:a |professional )?(?:cleaning|service|cleaner))\b",
    re.IGNORECASE,
)


def match_job(description, area, need=None, bathroom=None):
    if NO_NEED.search(description) or area == OTHER_AREAS[1] or need == OTHER_NEEDS[0]:
        return "No paid package suggested for this request.", None
    if OUT_OF_SCOPE.search(description) or area == OTHER_AREAS[0]:
        return "No verified package covers this request. Browse the relevant catalogue or seek specialist advice.", None
    if not area or not need:
        return "Confirm the area and scope so we can check the catalogue.", None
    if area == "Bathroom" and bathroom != BATHROOM_GUARD[0]:
        return "This prototype cannot confirm package fit for this bathroom or floor material.", None
    package = PACKAGES.get((area, need))
    if package is None:
        return "No verified match for the selected scope. You can revise your answers or browse the catalogue.", None
    return f"Matches {area.lower()} and the scope you confirmed: {need.lower()}.", package


def render():
    import streamlit as st

    st.title("Help Me Choose")
    st.markdown("**Find a cleaning package that fits your job.**")
    st.caption("Independent NextLeap prototype · Delhi NCR catalogue · No account or booking required")
    st.markdown(
        "Describe what needs cleaning, confirm the scope, and compare the result with the official listing. "
        "Keep your description free of names, addresses and phone numbers."
    )
    with st.form("cleaning_job"):
        description = st.text_area("What needs cleaning?", max_chars=500, placeholder="Example: Grease on my kitchen cabinets, tiles and sink")
        submitted = st.form_submit_button("Check my task", type="primary")
    if submitted:
        if len(description.strip()) < 5:
            st.session_state.pop("cleaning_input", None)
            st.warning("Enter a short description of the work you need.")
        else:
            st.session_state.cleaning_input = description.strip()
            st.session_state.cleaning_revision = st.session_state.get("cleaning_revision", 0) + 1
            st.session_state.pop("cleaning_result", None)
    job = st.session_state.get("cleaning_input")
    if not job:
        st.link_button("Back to Discovery Studio", "./")
        return

    st.subheader("Confirm what you need")
    guess = infer_area(job)
    if guess:
        st.info(f"Text classifier suggestion: {guess}. Check or change the area below.")
    else:
        st.caption("Select the area yourself. The text classifier needs more detail.")
    areas = tuple(CATALOGUE) + OTHER_AREAS
    revision = st.session_state.cleaning_revision
    area = st.selectbox("Which area needs cleaning?", areas, index=areas.index(guess) if guess else None,
                        key=f"clean_area_{revision}")
    need = bathroom = None
    if area in CATALOGUE:
        needs = tuple(task for category, task in PACKAGES if category == area) + OTHER_NEEDS
        need = st.selectbox("What needs attention?", needs, index=None, key=f"clean_scope_{revision}_{area}")
    if area == "Bathroom" and need not in OTHER_NEEDS and need is not None:
        bathroom = st.selectbox("What kind of bathroom is it?", BATHROOM_GUARD, index=None,
                                key=f"clean_floor_{revision}")
    inputs = (revision, area, need, bathroom)
    ready = area in OTHER_AREAS or bool(need and (area != "Bathroom" or need in OTHER_NEEDS or bathroom))
    if st.button("Find a package", type="primary", disabled=not ready):
        st.session_state.cleaning_result = inputs
    if st.session_state.get("cleaning_result") == inputs:
        why, package = match_job(job, area, need, bathroom)
        with st.container(border=True):
            if package:
                st.subheader(package.name)
                st.write(why)
                st.markdown("**What it covers**")
                st.write(package.scope)
                st.markdown("**Check before choosing**")
                st.write(package.check)
                st.markdown(f"**Catalogue snapshot · starts at ₹{package.starting_price:,}**")
                st.caption("Public Delhi NCR listings checked 12 December 2026. Confirm the current price and availability with Urban Company.")
            else:
                st.subheader("No package recommended")
                st.write(why)
            if area in CATALOGUE:
                st.link_button("Check the official catalogue", CATALOGUE[area])
    with st.expander("Browse catalogue without a recommendation"):
        for category, url in CATALOGUE.items():
            st.link_button(category, url)
    st.link_button("Back to Discovery Studio", "./")


if __name__ == "__main__":
    render()
