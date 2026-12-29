import argparse
from pathlib import Path

from matcher.scorer import score


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Score a resume against a job description")
    parser.add_argument("resume", type=Path, help="resume text file")
    parser.add_argument("job", type=Path, help="job description text file")
    args = parser.parse_args(argv)

    result = score(
        args.resume.read_text(encoding="utf-8"),
        args.job.read_text(encoding="utf-8"),
    )
    print(f"Score:   {result['score']}/100")
    print(f"Matched: {', '.join(result['matched']) or 'none'}")
    print(f"Missing: {', '.join(result['missing']) or 'none'}")