"""Convert all playing-card SVGs in a directory to PNG files.

Install the dependency with: python -m pip install CairoSVG
"""

import argparse
from pathlib import Path


def main():
    project_dir = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(
        description="Convert playing-card SVG files to PNG images."
    )
    parser.add_argument(
        "--input-dir",
        type=Path,
        default=project_dir / "cards" / "svg",
        help="Directory containing SVG files (default: cards/svg)",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=project_dir / "cards" / "png",
        help="Directory for PNG files (default: cards/png)",
    )
    parser.add_argument(
        "--scale",
        type=float,
        default=3,
        help="Rasterization scale (default: 3; cards become 720x1008 px)",
    )
    args = parser.parse_args()

    if args.scale <= 0:
        parser.error("--scale must be greater than 0")

    input_dir = args.input_dir.resolve()
    output_dir = args.output_dir.resolve()
    if not input_dir.is_dir():
        parser.error(f"SVG input directory does not exist: {input_dir}")

    svg_files = sorted(input_dir.glob("*.svg"))
    if not svg_files:
        parser.error(f"No SVG files found in: {input_dir}")

    try:
        import cairosvg
    except ImportError:
        parser.error(
            "CairoSVG is required. Install it with: "
            "python -m pip install CairoSVG"
        )

    output_dir.mkdir(parents=True, exist_ok=True)
    for svg_file in svg_files:
        png_file = output_dir / f"{svg_file.stem}.png"
        cairosvg.svg2png(
            url=str(svg_file),
            write_to=str(png_file),
            scale=args.scale,
        )

    print(f"Converted {len(svg_files)} SVG files to PNG in: {output_dir}")


if __name__ == "__main__":
    main()
