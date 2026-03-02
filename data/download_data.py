import requests
from pathlib import Path

URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/00502/online_retail_II.xlsx"
OUTPUT_FILE = Path(__file__).resolve().parent / "online_retail.xlsx"


def download_dataset():
    if OUTPUT_FILE.exists():
        print("Dataset already exists.")
        return

    print("Downloading dataset...")
    try:
        response = requests.get(URL, stream=True, timeout=60)
        response.raise_for_status()

        with open(OUTPUT_FILE, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)

        file_size_mb = OUTPUT_FILE.stat().st_size / (1024 * 1024)
        print("Download completed successfully.")
        print(f"File size: {file_size_mb:.2f} MB")
    except requests.RequestException as e:
        print(f"Download failed: {e}")
        raise
    except OSError as e:
        print(f"Failed to save file: {e}")
        raise


def main():
    download_dataset()


if __name__ == "__main__":
    main()
