from util_0 import top_doc

def test_best_score_in_middle():
    assert top_doc([0.2, 0.9, 0.5], ["refund", "shipping", "support"]) == "shipping"

def test_integer_scores_catch_value_vs_position_bug():
    assert top_doc([2, 0, 1], ["refund", "shipping", "support"]) == "refund"