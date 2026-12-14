import json
import subprocess
from decimal import Decimal
from pathlib import Path


PROGRAM = Path("/app/reconcile.py")


def run_reconcile(tmp_path, rows):
    csv_file = tmp_path / "transactions.csv"
    output_file = tmp_path / "summary.json"

    csv_file.write_text(
        "tx_id,timestamp,amount,status\n" + rows,
        encoding="utf-8"
    )

    result = subprocess.run(
        ["python", str(PROGRAM), str(csv_file), str(output_file)],
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, result.stderr
    assert output_file.exists()

    return json.loads(output_file.read_text())


def test_only_valid_status_is_counted(tmp_path):
    result = run_reconcile(
        tmp_path,
        "1,2026-01-01,100,valid\n"
        "2,2026-01-02,200,pending\n"
        "3,2026-01-03,300,failed\n"
    )

    assert result["valid_count"] == 1
    assert result["failed_count"] == 2
    assert Decimal(str(result["total_valid_amount"])) == Decimal("100")


def test_invalid_amount_counts_as_failed(tmp_path):
    result = run_reconcile(
        tmp_path,
        "1,2026-01-01,50,valid\n"
        "2,2026-01-02,invalid,valid\n"
    )

    assert result["valid_count"] == 1
    assert result["failed_count"] == 1
    assert Decimal(str(result["total_valid_amount"])) == Decimal("50")


def test_decimal_arithmetic_is_accurate(tmp_path):
    result = run_reconcile(
        tmp_path,
        "1,2026-01-01,0.1,valid\n"
        "2,2026-01-02,0.2,valid\n"
    )

    assert Decimal(str(result["total_valid_amount"])) == Decimal("0.3")


def test_missing_amount_counts_as_failed(tmp_path):
    result = run_reconcile(
        tmp_path,
        "1,2026-01-01,50,valid\n"
        "2,2026-01-02,,valid\n"
    )

    assert result["valid_count"] == 1
    assert result["failed_count"] == 1
    assert Decimal(str(result["total_valid_amount"])) == Decimal("50")


def test_default_file_arguments(tmp_path):
    csv_file = tmp_path / "transactions.csv"
    output_file = tmp_path / "summary.json"

    csv_file.write_text(
        "tx_id,timestamp,amount,status\n"
        "1,2026-01-01,100,valid\n",
        encoding="utf-8"
    )

    result = subprocess.run(
        ["python", str(PROGRAM)],
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, result.stderr
    assert output_file.exists()

    summary = json.loads(output_file.read_text())
    assert summary["valid_count"] == 1
    assert summary["failed_count"] == 0
    assert Decimal(str(summary["total_valid_amount"])) == Decimal("100")
