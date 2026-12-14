from datetime import date
from pathlib import Path

from streamlit.testing.v1 import AppTest

import mvp_cleaning as mvp
from india_directory import CITIES, inventory


APP_PATH = Path(__file__).resolve().parents[1] / "mvp_cleaning.py"


def button(app, label):
    return next(b for b in app.button if b.label == label)


def check(app):
    assert not app.exception, [(e.message, e.stack_trace) for e in app.exception]


def assert_layout(app, city):
    check(app)
    labels = {el.label for el in app.expander}
    assert {"Explore featured services", "💬 Ask UC Service Assistant", "Browse services across India",
            "Explore service categories", "Browse the complete service catalogue", "About this service guide"} <= labels
    pieces = " ".join(str(node.value) for node in app.markdown)
    for marker in ("Help Me Choose", "Your comparison shortlist", "Previous bookings",
                   "Describe your need", "Compare suitable options", "Choose on Urban Company"):
        assert marker in pieces, (city, marker)
    assert button(app, "Get AI recommendations →")
    assert app.selectbox(key="india_location").value == city
    if city != "Delhi NCR":
        assert "₹625" not in pieces, city


def test_featured_every_city():
    for city in [*CITIES, "All India"]:
        cards = list(mvp.local_featured(city))
        assert len(cards) == 6, city
        saved = {row[1]: row for row in inventory(city)} if city in CITIES else {}
        for title, _, _, _, price, time, url, _ in cards:
            if price == "Check city listing":
                assert not time and url == mvp.city_website(city)
            else:
                row = saved[title]
                assert price == (row[2] or "Price not recorded")
                assert time == (row[3] or "Duration not recorded")
                assert url.endswith("/" + row[4])
    assert next(c for c in mvp.local_featured("Agra") if c[0] == "Foam-jet AC service")[4] == "Starts at ₹599"


def test_local_matching_and_chat():
    agra_ac = mvp.local_service_matches("Agra", "My AC is not cooling")
    assert agra_ac and "AC & Appliance Repair" in [row[1] for row in agra_ac]
    assert not any("Foam" in row[1] for row in agra_ac)
    bathrooms = mvp.local_service_matches("Agra", "Clean two bathrooms")
    assert bathrooms[0][1] == "Classic cleaning (2 bathrooms)"
    assert bathrooms[0][2:4] == ("", "")
    assert mvp.local_service_matches("Agra", "shoulder massage") == []
    chat = mvp.assistant_reply("Clean two bathrooms", city="Agra")
    assert chat["rows"][0] == bathrooms[0] and not chat["offers"]
    follow = mvp.assistant_reply("option 1", context=chat, city="Agra")
    assert follow["rows"] == [bathrooms[0]]
    assert not mvp.assistant_reply("sharp shoulder pain", city="Agra")["rows"]
    assert mvp.assistant_reply("garage vehicle repair", city="Agra")["rows"] == []


def test_full_layout_and_checkout_when_switching_cities():
    app = AppTest.from_file(str(APP_PATH), default_timeout=15).run()
    assert_layout(app, "Delhi NCR")
    assert any("Foam-jet AC service" in str(n.value) and "₹625" in str(n.value) for n in app.markdown)
    app.selectbox(key="india_location").select("Agra").run()
    assert_layout(app, "Agra")
    assert any("Foam-jet AC service" in str(n.value) and "₹599" in str(n.value) for n in app.markdown)
    button(app, "Next →").click().run()
    check(app)
    assert any("Service 2 of 6" in str(n.value) for n in app.markdown)

    app.text_area(key="service_input").set_value("Clean two bathrooms")
    button(app, "Get AI recommendations →").click().run()
    check(app)
    assert any("Classic cleaning (2 bathrooms)" in str(n.value) and "Price not recorded" in str(n.value) for n in app.markdown)
    app.button(key="uc_save_local_result_0").click().run()
    check(app)
    assert button(app, "Remove Classic cleaning (2 bathrooms)")
    app.button(key="uc_checkout_local_result_0").click().run()
    check(app)
    assert app.session_state["uc_demo_checkout"]["city"] == "Agra"
    assert any("Price not recorded" in str(n.value) for n in app.markdown)
    button(app, "Continue →").click().run()
    check(app)
    assert app.selectbox(key="uc_checkout_day").value == date.today()
    button(app, "Continue to payment preview →").click().run()
    check(app)
    assert any("Payment preview" in str(n.value) for n in app.markdown)
    assert any("Recorded charge: Price not recorded" in str(n.value) for n in app.markdown)
    button(app, "Finish demo · return to results").click().run()
    check(app)

    button(app, "View previous bookings · Book again →").click().run()
    check(app)
    local = mvp.local_service_matches("Agra", "Clean two bathrooms")[0]
    app.selectbox(key="uc_prior_offer_Agra").set_value(local)
    button(app, "Add previous completed service").click().run()
    check(app)
    assert app.session_state["uc_previous_bookings_Agra"][0]["offer"] == local
    app.selectbox(key="india_location").select("Hyderabad").run()
    assert_layout(app, "Hyderabad")
    assert app.text_area(key="service_input").value == "Clean two bathrooms"
    assert not any("2 bathrooms" in b.label for b in app.button)
    app.selectbox(key="india_location").select("All India").run()
    assert_layout(app, "All India")
    app.selectbox(key="india_location").select("Agra").run()
    assert_layout(app, "Agra")
    assert button(app, "Remove Classic cleaning (2 bathrooms)")
    assert app.session_state["uc_previous_bookings_Agra"][0]["offer"] == local
    app.selectbox(key="india_location").select("Delhi NCR").run()
    assert_layout(app, "Delhi NCR")
    assert not any(b.label == "Remove Classic cleaning (2 bathrooms)" for b in app.button)
