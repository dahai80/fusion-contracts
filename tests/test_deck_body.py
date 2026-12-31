"""Strict deck slide payload contract (mirror of office_api.deck_ast).

Producers (deck pipeline patcher) validate payloads against these models so
invalid slides are dropped upstream instead of 422ing the whole patch round
in office-api (dahai80/fusion-cowork#977, run_6d8ca6e1588a).
"""

from __future__ import annotations

from fusion_contracts import validate_deck_slide_payload

VALID = {
    "slide_id": "s01_cover",
    "layout": "cover",
    "title": "华为昇腾深度洞察",
    "body": {"kind": "cover", "badges": ["2027"]},
}


def test_valid_cover_passes():
    assert validate_deck_slide_payload(VALID) == []


def test_valid_two_column_passes():
    slide = {
        "slide_id": "s02_split",
        "layout": "two_column_split",
        "title": "对照",
        "body": {
            "kind": "two_column_split",
            "left": {"heading": "左", "items": [{"label": "a", "detail": "b"}]},
            "right": {"heading": "右"},
        },
    }
    assert validate_deck_slide_payload(slide) == []


def test_pane_item_missing_detail_rejected():
    slide = {
        **VALID,
        "slide_id": "s03_split",
        "layout": "two_column_split",
        "body": {
            "kind": "two_column_split",
            "left": {"heading": "左", "items": [{"label": "a"}]},
            "right": {"heading": "右"},
        },
    }
    errors = validate_deck_slide_payload(slide)
    assert any("detail" in e for e in errors)


def test_layout_body_mismatch_rejected():
    slide = {
        **VALID,
        "slide_id": "s04_mismatch",
        "layout": "card_grid",
    }
    assert validate_deck_slide_payload(slide) != []


def test_bad_slide_id_rejected():
    assert validate_deck_slide_payload({**VALID, "slide_id": "bad id!"}) != []


def test_empty_title_rejected():
    assert validate_deck_slide_payload({**VALID, "title": ""}) != []


def test_non_dict_rejected():
    assert validate_deck_slide_payload(None) != []
    assert validate_deck_slide_payload([]) != []


def test_kpi_card_requires_value_label_detail():
    slide = {
        "slide_id": "s05_kpi",
        "layout": "kpi_grid",
        "title": "关键数字",
        "body": {
            "kind": "kpi_grid",
            "cards": [{"value": "2048", "label": "卡集群", "detail": " ScaleUp 集群实践"}],
        },
    }
    assert validate_deck_slide_payload(slide) == []
    broken = {
        **slide,
        "body": {"kind": "kpi_grid", "cards": [{"value": "2048", "label": "卡集群"}]},
    }
    assert validate_deck_slide_payload(broken) != []
