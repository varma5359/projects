from pathlib import Path


def save_analysis_outputs(results, output_dir):
    """Write named frames as deterministic CSV reports."""
    path = Path(output_dir)
    path.mkdir(exist_ok=True, parents=True)
    for name, frame in results.items():
        frame.to_csv(path / f"{name}.csv", index=False, float_format="%.8g")
