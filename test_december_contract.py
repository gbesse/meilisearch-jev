import unittest
from meilisearch_jev import search
class Contract(unittest.TestCase):
    def test_invalid_candidate_count_is_checked_before_copying_hits(self):
        class Sentinel(dict):
            def __deepcopy__(self,memo): self.fail("excess hits were copied")
        rows=[Sentinel(content='a'),Sentinel(content='b')]
        with self.assertRaisesRegex(ValueError,'excessive'):
            search('https://example.org','index','q','synthetic',candidates=1,
                   fetch=lambda url,body:{'hits':rows})
