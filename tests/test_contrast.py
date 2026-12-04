"""Contrast ratio tests straddling the AA normal-text threshold of 4.5.

Per issue #45 mutation testing finding: the normal-text AA threshold (4.5)
is not pinned. Test pairs sit far from the line with nothing between 4.0 and 4.5.

Two test cases straddle 4.5:
- #767676 vs #ffffff = 4.54 (passes)
- #787878 vs #ffffff = 4.41 (fails)
"""

from atlas_contrast import is_aa_compliant_normal, contrast_ratio

# Reference pairs from issue #45 suggestion:
# #767676 vs #ffffff = 4.54 (passes AA)
# #787878 vs #ffffff = 4.41 (fails AA)

PASS_PAIR = ("#767676", "#ffffff")  # ratio ~4.54, should pass
FAIL_PAIR = ("#787878", "#ffffff")  # ratio ~4.41, should fail

EXPECTED_PASS_RATIO = 4.54
EXPECTED_FAIL_RATIO = 4.41


def test_straddling_4_5_threshold():
    """Test that contrast ratio straddles the 4.5 AA threshold."""
    # Test passing pair
    ratio_pass = contrast_ratio(*PASS_PAIR)
    assert ratio_pass >= 4.5, (
        f"Expected pair {PASS_PAIR} to have ratio >= 4.5, got {ratio_pass:.2f}"
    )
    assert is_aa_compliant_normal(*PASS_PAIR), (
        f"Expected pair {PASS_PAIR} to be AA compliant"
    )

    # Test failing pair
    ratio_fail = contrast_ratio(*FAIL_PAIR)
    assert ratio_fail < 4.5, (
        f"Expected pair {FAIL_PAIR} to have ratio < 4.5, got {ratio_fail:.2f}"
    )
    assert not is_aa_compliant_normal(*FAIL_PAIR), (
        f"Expected pair {FAIL_PAIR} to NOT be AA compliant"
    )


def test_passing_pair_ratio():
    """Verify the passing pair ratio is approximately 4.54."""
    ratio = contrast_ratio(*PASS_PAIR)
    assert abs(ratio - EXPECTED_PASS_RATIO) < 0.02, (
        f"Expected ratio ~{EXPECTED_PASS_RATIO}, got {ratio:.2f}"
    )


def test_failing_pair_ratio():
    """Verify the failing pair ratio is approximately 4.41."""
    ratio = contrast_ratio(*FAIL_PAIR)
    assert abs(ratio - EXPECTED_FAIL_RATIO) < 0.02, (
        f"Expected ratio ~{EXPECTED_FAIL_RATIO}, got {ratio:.2f}"
    )


def test_black_on_white_max_contrast():
    """Black on white should have maximum contrast."""
    ratio = contrast_ratio("#000000", "#ffffff")
    assert ratio >= 10.0, f"Expected black/white ratio >= 10.0, got {ratio:.2f}"


def test_white_on_black_max_contrast():
    """White on black should have maximum contrast."""
    ratio = contrast_ratio("#ffffff", "#000000")
    assert ratio >= 10.0, f"Expected white/black ratio >= 10.0, got {ratio:.2f}"
