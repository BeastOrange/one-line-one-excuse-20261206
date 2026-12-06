"""Write the one-line bounty entry string to /output/entry.txt with a local fallback."""

from pathlib import Path
import shutil
import tempfile

ENTRY = (
    "We're delaying launch because the final boss filed a workplace complaint, "
    "HR sided with him, and now nobody on the team will look him in the eye."
)


def main() -> None:
    """Write ENTRY via a temporary file to /output/entry.txt or fall back locally."""
    content = f"{ENTRY}\n"
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", delete=False, suffix=".txt"
    ) as tmp:
        tmp.write(content)
        tmp_path = Path(tmp.name)

    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(tmp_path, target)
        print(f"Wrote entry to {target}")
    except OSError:
        fallback = Path("entry.txt")
        try:
            shutil.copyfile(tmp_path, fallback)
            print(f"Wrote entry to {fallback}")
        except OSError:
            print(f"Wrote entry to {tmp_path}")
            return
    tmp_path.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
