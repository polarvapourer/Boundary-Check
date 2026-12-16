# @Author: Ibrahim Bashir
# @Date: 16 December 2026
# @Version: 1.0.0
# The thinking part of Boundary Check. No window code lives here.

# "operator" is part of Python. It gives us comparisons such as <= as ordinary functions.
import operator

# The four comparisons a threshold rule can use. The text is looked up here,
# so nothing the user types is ever run as code.
COMPARE = {"<=": operator.le, "<": operator.lt, ">=": operator.ge, ">": operator.gt}

# For each comparison, the one that differs from it only at the limit itself.
BOUNDARY_SWAP = {"<=": "<", "<": "<=", ">=": ">", ">": ">="}


# Answers the question "does the rule allow this number?" with True or False.
def allowed(symbol, limit, number):
    return COMPARE[symbol](number, limit)


# Turns text such as "1=yes, 2=yes, 3=no" into a list of (number, expected answer).
def parse_tests(text):
    tests = []
    # Look at the pieces between the commas one at a time.
    for piece in text.split(","):
        # Skip empty pieces, for example after a trailing comma.
        if not piece.strip():
            continue
        # Split "2=yes" into "2" and "yes".
        number, _, answer = piece.partition("=")
        answer = answer.strip().lower()
        # Refuse anything that is not a clear yes or no.
        if answer not in ("yes", "no"):
            raise ValueError(f"'{piece.strip()}' needs =yes or =no after the number.")
        # Refuse anything that is not a whole number.
        try:
            tests.append((int(number), answer == "yes"))
        except ValueError:
            raise ValueError(f"'{number.strip()}' is not a whole number.") from None
    # A run with no tests would prove nothing.
    if not tests:
        raise ValueError("Write at least one test, for example 2=yes.")
    return tests


# Returns the tests where the code disagrees with what you expected.
def failures(symbol, limit, tests):
    return [(n, want) for n, want in tests if allowed(symbol, limit, n) != want]


# Makes three small deliberate faults ("mutants") of the rule.
def mutants(symbol, limit):
    return [
        # The comparison changes, for example <= becomes <.
        (BOUNDARY_SWAP[symbol], limit),
        # The limit moves down by one.
        (symbol, limit - 1),
        # The limit moves up by one.
        (symbol, limit + 1),
    ]


# For each mutant, lists the test numbers that notice it. An empty list means it survived.
def run_mutants(symbol, limit, tests):
    results = []
    for bad_symbol, bad_limit in mutants(symbol, limit):
        # A test notices the fault when the faulty rule gives an answer you did not expect.
        caught_by = [n for n, want in failures(bad_symbol, bad_limit, tests)]
        results.append((bad_symbol, bad_limit, caught_by))
    return results


# Builds the plain-English report that the window shows.
def report(symbol, limit, tests):
    lines = [f"Code under test: submissions {symbol} {limit}", ""]
    # First check the real rule against your expected answers.
    wrong = failures(symbol, limit, tests)
    if wrong:
        # Mutation testing only means something when the real code passes first.
        lines.append("The code disagrees with your expected answers:")
        for number, want in wrong:
            expected = "yes" if want else "no"
            got = "no" if want else "yes"
            lines.append(f"  input {number}: you expected {expected}, the code says {got}")
        lines.append("")
        lines.append("Reread the rule in words. Fix the code, or your test, then run again.")
        return "\n".join(lines)
    # The real rule passes, so now plant the faults.
    lines.append("All your tests pass. Now the planted faults:")
    caught = 0
    for bad_symbol, bad_limit, caught_by in run_mutants(symbol, limit, tests):
        if caught_by:
            caught += 1
            found = ", ".join(str(n) for n in caught_by)
            lines.append(f"  {bad_symbol} {bad_limit}: caught by input {found}")
        else:
            lines.append(f"  {bad_symbol} {bad_limit}: SURVIVED, no test noticed")
    lines.append("")
    lines.append(f"Caught {caught} of 3 faults.")
    return "\n".join(lines)