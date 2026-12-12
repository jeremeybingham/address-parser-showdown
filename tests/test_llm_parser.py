"""The local LLM adapter's placement and prompt pieces (no server needed)."""

from adapters.base import Mapping, Span
from adapters.llm_parser import FEW_SHOT, LlmFewShotAdapter, output_labels, place, response_schema


def test_place_in_order_ignoring_case_and_skipping_rewrites():
    text = "12 n oak st, Fairview TX 75069"
    pieces = [("12", "a"), ("N", "b"), ("Oak", "c"), ("Street", "d"), ("Fairview,", "e"), ("TX", "f"), ("75069", "g")]
    assert place(text, pieces) == [
        Span(0, 2, "a"),
        Span(3, 4, "b"),
        Span(5, 8, "c"),
        Span(13, 21, "e"),
        Span(22, 24, "f"),
        Span(25, 30, "g"),
    ]


def test_place_never_goes_back():
    assert place("5 5th Ave", [("5th", "street_name"), ("5", "house_number_value")]) == [Span(2, 5, "street_name")]


def test_labels_schema_examples_and_mapping_agree():
    labels = output_labels()
    assert response_schema()["properties"]["parts"]["items"]["properties"]["label"]["enum"] == labels
    assert Mapping("llm").native_labels == set(labels)
    for text, pieces in FEW_SHOT:
        spans = place(text, pieces)
        assert len(spans) == len(pieces)
        assert {lab for _, lab in pieces} <= set(labels)
        covered = {i for s in spans for i in range(s.start, s.end)}
        assert all(i in covered for i, ch in enumerate(text) if ch.isalnum())


def test_each_llm_adapter_has_its_mapping_file():
    """The scorer loads `Mapping(parser name)`: the 2026-12-11 run failed at scoring without `llm_fewshot.toml`."""
    assert Mapping("llm").rules == Mapping("llm_fewshot").rules
    assert LlmFewShotAdapter.name == "llm_fewshot"
