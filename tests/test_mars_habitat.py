import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from mars_habitat.core import design, demo, grafico_svg, DEMO_INPUT
from mars_habitat.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class Core(unittest.TestCase):
    def test_demo_deterministic(self):
        self.assertEqual(demo(), demo())
    def test_floor_and_volume(self):
        m = demo()["metrics"]
        self.assertEqual(m["floor_area"], 314)
        self.assertEqual(m["volume"], 2094)
        self.assertEqual(m["area_pp"], 52.4)
    def test_needs(self):
        m = demo()["metrics"]
        self.assertEqual((m["water_t"], m["o2_t"], m["food_t"]), (12.0, 2.5, 5.4))
    def test_coverage_and_stored(self):
        m = demo()["metrics"]
        self.assertEqual(m["coverage"], 92)
        self.assertEqual(m["stored_t"], 6.4)
    def test_shielding_dose(self):
        base = dict(DEMO_INPUT, shield_m=0)
        self.assertEqual(design(base)["metrics"]["dose"], 100)
        self.assertLess(demo()["metrics"]["dose"], 30)
    def test_verdict_gap(self):
        weak = dict(DEMO_INPUT, crew=24, radius_m=3, isru_water=0, isru_o2=0)
        self.assertEqual(design(weak)["verdict"], "v_gap")
    def test_validation(self):
        for bad in ({"crew": 0}, {"days": 10}, {"radius_m": 99}, {"isru_o2": -1}):
            with self.assertRaises(ValueError):
                design(dict(DEMO_INPUT, **bad))
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("ARA 1430", grafico_svg())

class I18n(unittest.TestCase):
    def test_dictionaries_same_keys(self):
        blocks = {}
        for lang in ("en", "pt", "es"):
            m = re.search(r'"%s": \{(.*?)\}' % lang, PAGE)
            self.assertIsNotNone(m, lang)
            blocks[lang] = set(re.findall(r'"([a-z_0-9]+)":', m.group(1)))
        self.assertEqual(blocks["en"], blocks["pt"])
        self.assertEqual(blocks["en"], blocks["es"])
        self.assertGreater(len(blocks["en"]), 25)
    def test_selector_and_default(self):
        for token in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                      'localStorage.getItem("ara1430-lang")||"en"', '<html lang="en">'):
            self.assertIn(token, PAGE)
    def test_readmes_link_each_other(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            text = open(os.path.join(ROOT, name), encoding="utf-8").read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text)
    def test_example_matches_demo_input(self):
        data = json.load(open(os.path.join(ROOT, "exemplo", "habitat.json")))
        self.assertEqual(data, DEMO_INPUT)

if __name__ == "__main__":
    unittest.main()
