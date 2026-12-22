"""Download the OECD public-use files and prepare the data files used by the notebooks.

Usage, from the root folder of the repository:

    python dataset/download_data.py              prepare the files that are missing
    python dataset/download_data.py --rebuild    prepare all files again from the OECD archives

The official archives are stored unchanged in dataset/raw/ (about 170 MB, ignored by git). The variables
used in the study are written to dataset/ as compressed CSV files with the original OECD names and codes.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import ssl
import sys
import time
import urllib.request
import zipfile
from pathlib import Path

import pandas as pd

DATASET = Path(__file__).resolve().parent
RAW = DATASET / "raw"
SERVER = "https://webfs.oecd.org/talis/"

# Official archives: folder on the OECD server and SHA-256 of the version analysed in the study.
ARCHIVES = {
    "SSGINTS2_csv.zip": ("2024/3S/", "fe492ab43b14749c9020742645b80aa0e8a8ed9a61fb93aba7a3c9cac256a5a2"),
    "SLGINTS2_csv.zip": ("2024/3S/", "f9f7aa6b1ece0f846bdd6402c36fa44167a0ab55e2df8f4150aa128c68f75a1d"),
    "TALIS-Starting-Strong-Combined-STATA.zip": ("", "2f01c9c7050896aa5beff7ffb93fa5efd9f78634fa03e915b44274b453eb84f2"),
    "TALIS2024_teachers_NoESE_CSV.zip": ("2024/core/", "c6462a208ea44b12ee4bf5decd0bab047edbb67d381b0ab3153cba4c0f309074"),
}


def ssl_context() -> ssl.SSLContext:
    """Use the certificates of certifi when it is installed, otherwise those of the system."""
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        return ssl.create_default_context()


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while chunk := handle.read(1 << 20):
            digest.update(chunk)
    return digest.hexdigest()


def download(url: str, target: Path) -> None:
    """Download one file in blocks and show the progress in steps of 10 %."""
    part = target.with_name(target.name + ".part")
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=120, context=ssl_context()) as response, open(part, "wb") as out:
        total, done, step = int(response.headers.get("Content-Length", 0)), 0, 0
        while chunk := response.read(1 << 20):
            out.write(chunk)
            done += len(chunk)
            if total and 10 * done // total > step:
                step = 10 * done // total
                print(f"\r  downloading {target.name}: {done / 1e6:.0f} of {total / 1e6:.0f} MB", end="", flush=True)
    print()
    if total and done != total:
        raise OSError(f"incomplete download ({done} of {total} bytes)")
    part.replace(target)


def fetch(name: str, attempts: int = 3) -> Path:
    """Return the local copy of an official archive; download it if it is not in dataset/raw/."""
    folder, expected = ARCHIVES[name]
    url, target = SERVER + folder + name, RAW / name
    RAW.mkdir(exist_ok=True)
    for attempt in range(1, attempts + 1):
        if target.exists():
            break
        try:
            download(url, target)
        except OSError as error:
            if attempt == attempts:
                sys.exit(f"\nCould not download {url}\n  {error}\n"
                         f"Download the file in a browser, save it as {target} and run the command again.")
            time.sleep(5 * attempt)
    if sha256(target) != expected:
        print(f"  note: {name} differs from the version analysed in the study; results may differ.")
    return target


def staff_2024() -> pd.DataFrame:
    """TALIS Starting Strong 2024, staff of pre-primary education (ISCED 02)."""
    with zipfile.ZipFile(fetch("SSGINTS2_csv.zip")) as archive, archive.open("SSGINTS2.csv") as handle:
        frame = pd.read_csv(handle, low_memory=False)
    topics = [f"SS2G{block}{letter}" for block in (14, 16, 19, 24) for letter in "ABCDEFGHIJKLMNO"]
    columns = (["IDCNTPOP", "CNTRY", "IDSETTING", "IDSTAFF", "QUESTIONNAIRETYPE", "S2SETCHD", "S2SNOPD"]
               + [c for c in frame.columns if c in topics]
               + ["SS2G25K"] + [f"SS2G30{c}" for c in "ABCDEF"]
               + ["SS2G47M", "S2PRONUR", "S2SELF", "S2SISCED", "S2SEXPGR", "S2SROLEGR", "S2SEMPGR",
                  "S2SPRPTGDIS", "S2SNUMCHDTG", "STAFFWGT"] + [f"SRWGT{i}" for i in range(1, 93)])
    return frame.loc[frame["IDPOP"] == 2, columns]


def leaders_2024() -> pd.DataFrame:
    """TALIS Starting Strong 2024, leaders of pre-primary centres (ISCED 02)."""
    with zipfile.ZipFile(fetch("SLGINTS2_csv.zip")) as archive, archive.open("SLGINTS2.csv") as handle:
        frame = pd.read_csv(handle, low_memory=False)
    return frame.loc[frame["IDPOP"] == 2, ["IDCNTPOP", "IDSETTING", "SL2G37A", "SL2G37B", "SL2G42D"]]


def staff_2018() -> pd.DataFrame:
    """TALIS Starting Strong 2018, staff of pre-primary education (ISCED 02), Stata format."""
    with zipfile.ZipFile(fetch("TALIS-Starting-Strong-Combined-STATA.zip")) as archive:
        content = archive.read("TALIS-Starting-Strong-Combined-STATA/STATA/BSGINTS1.dta")
    frame = pd.read_stata(io.BytesIO(content), convert_categoricals=False)
    codes = pd.read_stata(io.BytesIO(content), convert_categoricals=False, convert_missing=True)
    frame.columns = codes.columns = [c.upper() for c in frame.columns]
    items = [f"SS1G{block}{letter}" for block in (12, 14) for letter in "ABCDEGHIJKLMNOPQ"]
    # The Stata missing value ".b" means "logically not applicable" and is written as code 6.
    recoded = pd.DataFrame({c: frame[c].where(codes[c].map(str) != ".b", 6) for c in items})
    frame = frame.drop(columns=items).join(recoded)
    return frame[["CNTRY", "IDCENTRE", "IDSTAFF", "SS1G10", "SS1G09", "SS1G06B"] + items
                 + [f"SS1G16{c}" for c in "IJKL"] + ["S1PRONU", "STAFFWGT"] + [f"SRWGT{i}" for i in range(1, 93)]]


def teachers_2024() -> pd.DataFrame:
    """TALIS 2024, teachers of lower-secondary education (ISCED 2)."""
    columns = (["CNTRY", "IDSCHOOL", "IDTEACH", "TCHWGT"] + [f"TRWGT{i}" for i in range(1, 101)]
               + [f"TT4G07{c}" for c in "ABCDEFG"] + [f"TT4G21{c}" for c in "ABCDEFGHIJKLMNOS"]
               + ["TT4G24E", "TT4G27M"] + [f"TT4G33{c}" for c in "ABCDEFG"]
               + ["TT4G04", "T4SEDRT", "T4SEINS", "T4TYEXPTT"])
    with zipfile.ZipFile(fetch("TALIS2024_teachers_NoESE_CSV.zip")) as archive, archive.open("btgintt4.csv") as handle:
        return pd.read_csv(handle, sep=";", usecols=columns)[columns]


# Data file: function that prepares it and number of records in the study.
FILES = {
    "talis_starting_strong_2024_staff.csv.gz": (staff_2024, 16_120),
    "talis_starting_strong_2024_leaders.csv.gz": (leaders_2024, 3_048),
    "talis_starting_strong_2018_staff.csv.gz": (staff_2018, 10_244),
    "talis_2024_teachers.csv.gz": (teachers_2024, 194_521),
}


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare the data files of the study from the OECD public-use files.")
    parser.add_argument("--rebuild", action="store_true", help="prepare all files again, also those already present")
    rebuild = parser.parse_args().rebuild
    for name, (prepare, records) in FILES.items():
        target = DATASET / name
        if target.exists() and not rebuild:
            print(f"{name}: already present")
            continue
        print(f"{name}: preparing")
        frame = prepare()
        part = target.with_name(name + ".part")
        frame.to_csv(part, index=False, compression={"method": "gzip", "compresslevel": 9, "mtime": 0})
        part.replace(target)
        note = "" if len(frame) == records else f" (the study used {records:,})"
        print(f"  saved {len(frame):,} records, {frame.shape[1]} variables{note}")
    print("The data are ready. Run the notebooks in the folder notebooks/ in order, 01 to 06.")


if __name__ == "__main__":
    main()
