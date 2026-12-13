"""Offline regression tests: no real booking, payment, credentials or network."""
import os
import sys
import types
import unittest
from datetime import date, timedelta
from unittest.mock import patch

st = types.ModuleType("streamlit")
st.session_state = {}
st.secrets = {}
groq = types.ModuleType("groq")
groq.Groq = lambda **kw: (_ for _ in ()).throw(AssertionError("Offline test called AI"))
sys.modules["streamlit"] = st
sys.modules["groq"] = groq
from service_language import normalize
from mvp_cleaning import (ai_topics, declines_request, detect_topics, offers_for,
    open_demo_checkout, demo_checkout_step, save_demo_schedule, close_demo_checkout,
    toggle_saved, OFFERS)

class Regression(unittest.TestCase):
    def setUp(self):
        st.session_state.clear()
        self.env = patch.dict(os.environ, {"GROQ_API_KEY": ""})
        self.env.start()
        self.addCleanup(self.env.stop)

    def test_aliases(self):
        for query, fragment in [
            ("ac serviceing", "ac service"), ("WM repair", "washing machine repair"),
            ("RO repair", "water purifier repair"),
            ("mujhe baithak saaf karwana hai", "living room cleaning"),
            ("frij kharab hai", "fridge repair"), ("AC thanda nahi kar raha", "ac not cooling"),
            ("washing machine se pani nahi nikal raha", "washing machine not draining"),
            ("kandhe ki maalish", "shoulder massage"),
        ]:
            with self.subTest(query=query):
                self.assertIn(fragment, normalize(query))

    def test_repairs(self):
        for query, topic in [
            ("AC not cooling", "AC diagnosis"), ("washing machine not draining", "Washing machine check-up"),
            ("my fridge isn't cooling", "Refrigerator check-up"), ("RO water purifier leaking", "RO repair"),
            ("AC thanda nahi kar raha", "AC diagnosis"), ("WM repair", "Washing machine check-up"),
        ]:
            with self.subTest(query=query):
                topics, _, _ = ai_topics(normalize(query))
                self.assertIn(topic, topics)
                self.assertTrue(offers_for(topic, normalize(query)))

    def test_scope_and_guardrails(self):
        topics, route, question = ai_topics(normalize("mujhe baithak saaf karwana hai"))
        self.assertEqual(topics, [])
        self.assertEqual(route, "Room cleaning scope")
        self.assertIn("living room", question)
        for query in ("car repair", "something is broken", "machine not working", "no service needed", "koi service nahi chahiye", "cancel my booking", "shoulder pain"):
            with self.subTest(query=query):
                self.assertEqual(ai_topics(query)[0], [])
        self.assertTrue(declines_request("koi service nahi chahiye"))
        self.assertIn("Full apartment", detect_topics("clean my entire flat"))
        self.assertIn("Shoulder massage", detect_topics("need shoulder massage"))

    def test_demo_state(self):
        open_demo_checkout(0)
        self.assertEqual(st.session_state["uc_demo_checkout"]["step"], 1)
        demo_checkout_step(2)
        day = date.today() + timedelta(days=2)
        st.session_state["uc_checkout_day"] = day
        st.session_state["uc_checkout_period"] = "Afternoon"
        save_demo_schedule()
        self.assertEqual(st.session_state["uc_demo_checkout"], {"offer": 0, "step": 3, "date": day, "period": "Afternoon"})
        demo_checkout_step(2)
        self.assertEqual(st.session_state["uc_demo_checkout"]["date"], day)
        close_demo_checkout()
        self.assertNotIn("uc_demo_checkout", st.session_state)

    def test_chat(self):
        from mvp_cleaning import assistant_reply
        first = assistant_reply("AC service")
        self.assertEqual(first["pending"], "ac")
        second = assistant_reply("not cooling", first)
        self.assertTrue(second["offers"])
        self.assertTrue(all(OFFERS[i].topic == "AC diagnosis" for i in second["offers"]))
        price = assistant_reply("price", second)
        self.assertEqual(price["offers"], second["offers"])
        for q in ("car repair", "no service needed", "cancel my booking", "shoulder pain"):
            with self.subTest(q=q):
                answer = assistant_reply(q, second)
                self.assertFalse(answer["offers"])
                self.assertFalse(answer["rows"])
        self.assertEqual(assistant_reply("machine not working")["pending"], "machine")
        self.assertTrue(assistant_reply("washing machine", {"pending":"machine"})["offers"])
        self.assertTrue(assistant_reply("AC repair", city="All India")["text"].startswith("Choose"))

    def test_compare_limit(self):
        self.assertGreaterEqual(len(OFFERS), 4)
        for index in range(4):
            toggle_saved(index)
        self.assertEqual(st.session_state["uc_saved_offers"], [0, 1, 2])
        toggle_saved(1)
        self.assertEqual(st.session_state["uc_saved_offers"], [0, 2])

if __name__ == "__main__":
    unittest.main()
