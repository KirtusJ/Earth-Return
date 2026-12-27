"""Package the checked play directory. Run after tools/build.py."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

PLAY = Path(__file__).resolve().parents[1] / "play"
ARCHIVE = PLAY / "Earth-Return.zip"


def bundle():
    files = {"SHA256SUMS", "NOTICE.txt", "README.txt"}
    for row in (PLAY / "SHA256SUMS").read_text(encoding="ascii").splitlines():
        digest, name = row.split()
        if name not in ("earth-return", "earth-return.exe", "return.canary"):
            raise ValueError(name)
        if sha256((PLAY / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Hash mismatch for {name}")
        files.add(name)
    if len(files) != 6:
        raise ValueError("Incomplete release manifest")
    with ZipFile(ARCHIVE, "w") as archive:
        for name in sorted(files):
            item = ZipInfo("Earth Return/" + name, (2026, 12, 27, 0, 46, 0))
            item.create_system = 3
            item.external_attr = (0o100755 if name == "earth-return" else 0o100644) << 16
            archive.writestr(item, (PLAY / name).read_bytes(),
                             compress_type=ZIP_DEFLATED, compresslevel=9)
    print(ARCHIVE.name, sha256(ARCHIVE.read_bytes()).hexdigest())


if __name__ == "__main__":
    bundle()
