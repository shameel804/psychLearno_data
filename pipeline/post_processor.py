import shutil
from pathlib import Path
from .validator import validate_course


def process_course(
    course_id: str,
    staging_dir: str,
    output_dir: str,
    force: bool = False,
    clean_staging: bool = False,
) -> bool:
    """Validate staged raw outputs, copy them to v1/courses/<course_id>, and optionally clean staging."""
    raw_dir = Path(staging_dir) / course_id / "raw"
    final_dir = Path(output_dir) / course_id

    if final_dir.exists() and not force:
        print(f"⏭️ Skipping '{course_id}': already exists in {final_dir} (use --force to overwrite).")
        return True

    if not raw_dir.exists():
        print(f"❌ Error: Raw directory not found at {raw_dir}")
        print("Please ensure the AI agent has generated the files before running process.")
        return False

    print(f"🔍 Validating raw data in {raw_dir}...")
    report = validate_course(raw_dir, course_id, strict_missing=True, strict_format=True)

    if report.has_errors():
        print(f"❌ Validation failed with {len(report.errors)} error(s). Please rectify these errors in raw data:")
        for idx, err in enumerate(report.errors, 1):
            print(f"  {idx}. {err}")
        return False

    print("📦 Validation passed. Saving files to final directory...")

    if force and final_dir.exists():
        shutil.rmtree(final_dir)

    final_dir.mkdir(parents=True, exist_ok=True)
    shutil.copytree(raw_dir, final_dir, dirs_exist_ok=True)

    print(f"🔍 Re-validating final output in {final_dir}...")
    final_report = validate_course(final_dir, course_id, strict_missing=True, strict_format=True)
    if final_report.has_errors():
        print(f"❌ Final output validation failed with {len(final_report.errors)} error(s):")
        for idx, err in enumerate(final_report.errors, 1):
            print(f"  {idx}. {err}")
        return False

    if clean_staging:
        staging_root = Path(staging_dir)
        if staging_root.exists():
            shutil.rmtree(staging_root)
            print(f"🧹 Deleted staging folder: {staging_root}")

    return True
