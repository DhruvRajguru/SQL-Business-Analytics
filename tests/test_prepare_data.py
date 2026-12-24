"""Unit tests for source-data validation and normalization."""
import pandas as pd
import pytest

from scripts.prepare_data import REQUIRED, prepare_frame


def sample_frame() -> pd.DataFrame:
    return pd.DataFrame({
        "InvoiceNo": [" 536365 ", "C536366"],
        "StockCode": [" 85123A ", "22423"],
        "Description": [" White Mug ", "Gift"],
        "Quantity": ["6", "-2"],
        "InvoiceDate": ["2010-12-01 08:26:00", "not-a-date"],
        "UnitPrice": ["2.55", "invalid"],
        "CustomerID": ["17850", None],
        "Country": [" United Kingdom ", "France"],
        "UnusedColumn": [1, 2],
    })


def test_prepare_frame_selects_required_columns_and_normalizes_values():
    prepared = prepare_frame(sample_frame())

    assert list(prepared.columns) == REQUIRED
    assert prepared.loc[0, "InvoiceNo"] == "536365"
    assert prepared.loc[1, "InvoiceNo"] == "C536366"
    assert prepared.loc[0, "StockCode"] == "85123A"
    assert prepared.loc[0, "Country"] == "United Kingdom"
    assert prepared.loc[0, "Quantity"] == 6
    assert prepared.loc[1, "Quantity"] == -2
    assert prepared.loc[0, "CustomerID"] == 17850
    assert pd.isna(prepared.loc[1, "CustomerID"])
    assert prepared.loc[0, "InvoiceDate"] == pd.Timestamp("2010-12-01 08:26:00")
    assert pd.isna(prepared.loc[1, "InvoiceDate"])
    assert prepared.loc[0, "UnitPrice"] == pytest.approx(2.55)
    assert pd.isna(prepared.loc[1, "UnitPrice"])


def test_prepare_frame_does_not_mutate_input():
    source = sample_frame()
    original = source.copy(deep=True)

    prepare_frame(source)

    pd.testing.assert_frame_equal(source, original)


def test_prepare_frame_reports_missing_required_columns():
    source = sample_frame().drop(columns=["InvoiceNo", "Country"])

    with pytest.raises(ValueError, match="Country.*InvoiceNo"):
        prepare_frame(source)
