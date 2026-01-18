import string
from generate_cryptogram import make_substitution, apply_mapping


def test_substitution_is_permutation():
    mapping = make_substitution(seed=1)
    # mapping should map A-Z to a permutation of A-Z
    keys = set(mapping.keys())
    values = set(mapping.values())
    assert keys == set(string.ascii_uppercase)
    assert values == set(string.ascii_uppercase)


def test_apply_mapping_preserves_case_and_nonletters():
    mapping = {ch: 'Z' if ch == 'A' else ch for ch in string.ascii_uppercase}
    text = "Abc-123!"
    coded = apply_mapping(text, mapping)
    assert coded[0] == 'Z'
    assert coded[1] == 'b'
    assert coded[3:] == '-123!'
