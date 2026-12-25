import unittest
from semantic_search import cosine, semantic_vector, lexical_score, search, load_workshops

class SemanticSearchTests(unittest.TestCase):
    def test_eight_fictional_workshops_have_required_fields(self):
        rows = load_workshops()
        self.assertEqual(len(rows), 8)
        for row in rows:
            self.assertTrue(row["title"] and row["category"] and row["date"])

    def test_cosine_calculation(self):
        self.assertAlmostEqual(cosine([1,0], [1,1]), 1 / (2 ** 0.5), places=6)
        self.assertAlmostEqual(cosine([1,0], [0,1]), 0.0, places=6)

    def test_three_relevant_queries_return_expected_workshop(self):
        cases = [
            ("how can I make websites usable for everyone", "W06"),
            ("put my app online using hosted cloud servers", "W05"),
            ("learn to stop phishing and protect passwords", "W03"),
        ]
        for query, expected_id in cases:
            self.assertEqual(search(query, limit=1)[0]["id"], expected_id)

    def test_unrelated_query_has_no_confident_match(self):
        result = search("banana smoothie recipe", limit=1)[0]
        self.assertLess(result["score"], 0.5)

    def test_lexical_paraphrase_gap_is_visible(self):
        lexical = lexical_score("protect accounts from fake messages", "Cybersecurity Essentials Understand password safety, phishing attacks, secure networks, and basic threat prevention.")
        semantic = cosine(semantic_vector("protect accounts from fake messages"), semantic_vector("Cybersecurity Essentials Understand password safety, phishing attacks, secure networks, and basic threat prevention."))
        self.assertLess(lexical, semantic)

if __name__ == "__main__":
    unittest.main(verbosity=2)
