import sys
import pandas as pd


def process_raw(input_path: str, output_path: str) -> None:
    raw = pd.read_csv(
        input_path,
        header=None,
        sep="\s+",
        names=[
            "YEAR",
            "DAY",
            "RANGE_AU",
            "SE_LAT_DEG",
            "SE_LON_DEG",
            "HG_LAT_DEG",
            "HG_LON_DEG",
            "IHG_LON_DEG",
        ],
        dtype={
            "YEAR": int,
            "DAY": int,
            "RANGE_AU": float,
            "SE_LAT_DEG": float,
            "SE_LON_DEG": float,
            "HG_LAT_DEG": float,
            "HG_LON_DEG": float,
            "IHG_LON_DEG": float,
        },
    )

    raw.to_csv(output_path, index=False)


if __name__ == "__main__":
    assert len(sys.argv) == 3, "Usage: python src/process.py <input_path> <output_path>"

    input_path = sys.argv[1]
    output_path = sys.argv[2]

    process_raw(input_path, output_path)
