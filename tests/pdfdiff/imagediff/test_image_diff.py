import os
import subprocess
import tempfile
from pathlib import Path

from hypothesis import given, settings

from src.pdfdiff.imagediff.image_diff import ImageDiff
from tests.data.images import images


def append_images(image_files: list[Path], output_file: Path) -> None:
    subprocess.run(
        [
            "magick",
            *[image.as_posix() for image in image_files],
            "+append",
            output_file.as_posix(),
        ],
        check=True,
        capture_output=True,
        text=True,
    )


@settings(max_examples=20)
@given(image1=images(), image2=images())
def test_diff(image1: Path, image2: Path) -> None:
    artifact_dir = os.getenv("PDFDIFF_TEST_ARTIFACTS_DIR")

    with tempfile.TemporaryDirectory() as temporary_dir:
        output_dir = Path(artifact_dir) if artifact_dir else Path(temporary_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        result_path = output_dir / f"{image1.stem}__{image2.stem}.png"
        diff_path = output_dir / f"{image1.stem}__{image2.stem}.diff.png"

        image_diff = ImageDiff()
        image_diff.diff(image1, image2, output_path=diff_path)

        append_images([image1, image2, diff_path], output_file=result_path)

        assert diff_path.is_file()
        assert diff_path.stat().st_size > 0
        assert result_path.is_file()
        assert result_path.stat().st_size > 0
