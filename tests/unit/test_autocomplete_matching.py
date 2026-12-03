import pytest

from odoo_playwright.selectors import match_record_option


def test_exact_label_wins_over_a_longer_one_that_contains_it():
    labels = ["PWTEST-service extra", "PWTEST-service"]
    assert match_record_option(labels, "product_id", "PWTEST-service") == 1


def test_display_name_prefix_is_matched():
    assert match_record_option(["[SKU-1] PWTEST-service"], "product_id", "PWTEST-service") == 0


def test_label_in_another_case_is_matched():
    assert match_record_option(["[100101010] VĂN PHÒNG HĐQT"], "analytic", "Văn phòng HĐQT") == 0


def test_no_match_yet_reports_nothing_instead_of_failing():
    assert match_record_option(["Đang tải..."], "partner_id", "PWTEST-customer") is None


def test_two_possible_records_are_rejected():
    with pytest.raises(ValueError, match="Ambiguous"):
        match_record_option(["Dự án A - 1", "Dự án A - 2"], "contract_project_id", "Dự án A")
