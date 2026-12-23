import pytest

from ui.components import normalize_font_weight


def test_font_weights_are_mapped_to_tk_supported_values():
    assert normalize_font_weight("medium") == "normal"
    assert normalize_font_weight("semibold") == "bold"
    assert normalize_font_weight("normal") == "normal"
    assert normalize_font_weight("bold") == "bold"


def test_font_weight_rejects_unsupported_values():
    with pytest.raises(ValueError):
        normalize_font_weight("heavy")
