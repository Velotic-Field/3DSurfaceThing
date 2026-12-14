from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
PACKAGES = {
    "PlotlyChartingKit": "PlotlyChartLibrary-dev-1.0.192.zip",
    "PlotlyPlots": "PlotlyPlots.zip",
}


def main():
    destination = ROOT / "dist"
    destination.mkdir(exist_ok=True)

    for folder, filename in PACKAGES.items():
        source = ROOT / "extensions" / folder
        metadata = source / "metadata.xml"
        ui = source / "ui"
        if not metadata.is_file() or not ui.is_dir():
            raise SystemExit(f"Missing extension metadata or widget source in {source}")

        output = destination / filename
        with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
            archive.write(metadata, "metadata.xml")
            archive.write(ui, "ui")
            for path in sorted(ui.rglob("*")):
                archive.write(path, path.relative_to(source).as_posix())
        print(output)


if __name__ == "__main__":
    main()
