import unittest

from quickcheck import bus_conditions, simple_conditions, text_record_conditions, TAXI_PRESENT


class QuickcheckRules(unittest.TestCase):
    def test_only_unambiguous_text_conditions(self):
        self.assertEqual(simple_conditions('市内在住の70歳以上の人'), {'age': 70})
        self.assertEqual(simple_conditions('65歳以上で運転免許を自主返納した人'),
                         {'age': 65, 'returned': True})
        self.assertEqual(simple_conditions('65歳以上で要介護（要支援）認定を受けている方'),
                         {'age': 65, 'certified': True})
        for value in ('記載なし', '75歳以上、または免許返納者', '免許を所持しない（返納含む）'):
            self.assertEqual(simple_conditions(value), {})

    def test_separate_taxi_path_or_unverified_record(self):
        record = {'k': 'care', 'age': '65歳以上の人', 'url': 'https://example.org/'}
        self.assertEqual(text_record_conditions(record, TAXI_PRESENT), {'age': 65})
        self.assertEqual(text_record_conditions({**record, 'henno_link': '返納者も対象'}, TAXI_PRESENT), {})
        self.assertEqual(text_record_conditions({**record, 'flag': '未確認'}, TAXI_PRESENT), {})

    def test_bus_status_and_alternative_route(self):
        city = {'status': 'active'}
        program = {'current': 'document_checked', 'age_min': 75, 'eligibility': '市内在住の75歳以上'}
        self.assertEqual(bus_conditions(city, program), {'age': 75})
        self.assertEqual(bus_conditions(city, {**program, 'current': 'needs_confirmation'}), {})
        self.assertEqual(bus_conditions(city, {**program, 'eligibility': '75歳以上または返納した人'}), {})
        self.assertEqual(bus_conditions({'status': 'ended'}, program), {})
