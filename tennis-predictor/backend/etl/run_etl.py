"""ETL entrypoint.

This is a skeleton to wire up the ETL stages:
- extract: download/read raw sources
- transform: clean/normalize and validate
- load: upsert into PostgreSQL

Later steps will implement:
- CDC/incremental loading
- lineage/logging
- data quality checks
"""

from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    raw_dir = root / "data" / "raw"
    processed_dir = root / "data" / "processed"
    logs_dir = root / "data" / "logs"

    raw_dir.mkdir(parents=True, exist_ok=True)
    processed_dir.mkdir(parents=True, exist_ok=True)
    logs_dir.mkdir(parents=True, exist_ok=True)

    print("[ETL] Skeleton run: directories ensured.")
    print(f"[ETL] raw: {raw_dir}")
    print(f"[ETL] processed: {processed_dir}")
    print(f"[ETL] logs: {logs_dir}")


if __name__ == "__main__":
    main()

