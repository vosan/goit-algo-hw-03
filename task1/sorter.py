import argparse
import shutil
from pathlib import Path


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Recursively copy and sort files from source directory into destination folder by extensions."
    )
    parser.add_argument("source", help="Path to source directory")
    parser.add_argument(
        "destination",
        nargs="?",
        default="dist",
        help="Path to destination directory (default: dist)",
    )
    return parser.parse_args()


def process_directory(src_path: Path, dst_path: Path):
    """Recursively walks through directories and copies files by extension."""
    try:
        for item in src_path.iterdir():
            # If directory — recurse
            if item.is_dir():
                process_directory(item, dst_path)

            # If file — copy
            elif item.is_file():
                try:
                    ext = item.suffix.lower().strip('.') or "no_extension"
                    ext_dir = dst_path / ext
                    ext_dir.mkdir(parents=True, exist_ok=True)

                    destination_file = ext_dir / item.name
                    shutil.copy2(item, destination_file)
                except Exception as e:
                    print(f"Error copying file {item}: {e}")
    except PermissionError:
        print(f"Permission denied: {src_path}")
    except FileNotFoundError:
        print(f"Not found: {src_path}")
    except Exception as e:
        print(f"Unexpected error in directory {src_path}: {e}")


def main():
    args = parse_arguments()

    source = Path(args.source)
    destination = Path(args.destination)

    if not source.exists() or not source.is_dir():
        print("Source directory does not exist or is not a directory.")
        return

    destination.mkdir(parents=True, exist_ok=True)

    print(f"Processing: {source} -> {destination}")
    process_directory(source, destination)
    print("Done! Files have been copied and sorted by extension.")


if __name__ == "__main__":
    main()

# Usage examples:
# `python sorter.py files output_folder` -> outputs to output_folder
# `python sorter.py files` -> outputs to dist folder by default
