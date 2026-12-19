from pathlib import Path


def export_healthcare_report(results, output_dir):
    """Publish only aggregate results."""
    folder = Path(output_dir)
    folder.mkdir(exist_ok=True)
    for name, frame in results.items():
        frame.to_csv(folder / f"{name}.csv", index=False, float_format="%.6g")
