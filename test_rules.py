# @Author: Ibrahim Bashir
# @Date: 16 December 2026
# @Version: 1.0.0

# Checks for rules.py. Run with: python -m unittest

# "unittest" is Python's built-in testing tool.
import unittest

import rules


# Every method whose name starts with "test_" is one check.
class BoundaryTests(unittest.TestCase):
    # Expected answers written from the words "at most two designs".
    def test_rule_from_words(self):
        self.assertTrue(rules.allowed("<=", 2, 1))
        self.assertTrue(rules.allowed("<=", 2, 2))
        self.assertFalse(rules.allowed("<=", 2, 3))

    # Without the input 2, the change from <= to < goes unnoticed.
    def test_fault_survives_without_the_limit(self):
        results = rules.run_mutants("<=", 2, rules.parse_tests("0=yes, 1=yes, 3=no"))
        self.assertEqual(results[0], ("<", 2, []))

    # With 1, 2 and 3, all three faults are caught.
    def test_three_inputs_catch_everything(self):
        results = rules.run_mutants("<=", 2, rules.parse_tests("1=yes, 2=yes, 3=no"))
        self.assertTrue(all(caught_by for _, _, caught_by in results))

    # A wrong rule must be reported, not scored.
    def test_wrong_code_is_reported(self):
        text = rules.report("<", 2, rules.parse_tests("2=yes"))
        self.assertIn("disagrees", text)

    # Bad typing gives a clear error.
    def test_bad_input(self):
        for bad in ("", "2", "two=yes", "2=maybe"):
            with self.assertRaises(ValueError):
                rules.parse_tests(bad)


# Lets you also run this file directly.
if __name__ == "__main__":
    unittest.main()