#!/usr/bin/env python3
"""
PsychLearno Course Generation Pipeline — Main CLI

Usage:
    # List pending courses from constants.dart (automatically skips courses in v1/courses/)
    python3 generate_pipeline.py queue

    # Show (or generate prompts for) the next pending course
    python3 generate_pipeline.py next [--prompts]

    # Generate prompts for a course (skips automatically if already in v1/courses/)
    python3 generate_pipeline.py prompts "course_id" ["Course Name"]
    python3 generate_pipeline.py prompts --next

    # Validate raw outputs in staging/
    python3 generate_pipeline.py validate-raw "course_id" [--strict-missing]

    # Process staged AI outputs -> validate + merge into v1/courses/
    python3 generate_pipeline.py process "course_id" [--clean-staging]

    # Validate existing course(s) in v1/courses/
    python3 generate_pipeline.py validate "course_id"
    python3 generate_pipeline.py validate --all [--strict]

    # Show status of a course or all courses
    python3 generate_pipeline.py status "course_id"
    python3 generate_pipeline.py status --all

    # Delete staging/ folder
    python3 generate_pipeline.py clean
"""
import argparse
import json
import shutil
import sys
from pathlib import Path

from pipeline.course_catalog import (
    get_course_by_id,
    get_pending_courses,
    is_course_generated,
    load_all_courses,
)
from pipeline.post_processor import process_course
from pipeline.prompt_generator import generate_master_instructions, generate_prompts_for_course
from pipeline.validator import validate_course

STAGING_DIR = "staging"
COURSES_DIR = "v1/courses"
CONSTANTS_FILE = "constants.dart"


def cmd_queue(args):
    """List courses from constants.dart, skipping those already in v1/courses/."""
    all_courses = load_all_courses(Path(CONSTANTS_FILE))
    pending = get_pending_courses(Path(CONSTANTS_FILE), Path(COURSES_DIR))
    completed = [c for c in all_courses if is_course_generated(c["id"], Path(COURSES_DIR))]

    if args.limit is not None and args.limit >= 0:
        pending_view = pending[: args.limit]
    else:
        pending_view = pending

    if args.json:
        payload = {
            "total": len(all_courses),
            "completedCount": len(completed),
            "pendingCount": len(pending),
            "pending": pending_view,
        }
        if args.include_completed:
            payload["completed"] = completed
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return

    print(f"\n📚 PsychLearno Course Queue ({CONSTANTS_FILE})")
    print(f"   Total: {len(all_courses)} | ✅ Existing in {COURSES_DIR}/ (Skipped): {len(completed)} | ⏳ Pending: {len(pending)}")
    print("=" * 72)

    if args.include_completed:
        print("Completed / Skipped:")
        for c in completed:
            print(f"  ⏭️  {c['id']} — {c['name']} ({c.get('category', '')})")
        print("-" * 72)

    if not pending_view:
        print("🎉 All courses in constants.dart already exist in v1/courses/!")
        return

    print("Pending Courses (in order):")
    for idx, c in enumerate(pending_view, 1):
        print(f"  {idx:2d}. {c['id']} | {c['name']} [{c.get('category', '')}, {c.get('estimatedHours', '?')}h]")
    print()


def cmd_next(args):
    """Show or initialize the next pending course from constants.dart."""
    pending = get_pending_courses(Path(CONSTANTS_FILE), Path(COURSES_DIR))
    if not pending:
        if args.json:
            print(json.dumps({"next": None, "pendingCount": 0}))
        else:
            print("🎉 No pending courses left! Every course in constants.dart exists in v1/courses/.")
        return

    course = pending[0]
    if args.prompts:
        _run_prompts_for_course(
            course_id=course["id"],
            course_name=course["name"],
            course_meta=course,
            force=args.force,
        )
        return

    if args.json:
        print(json.dumps({"next": course, "pendingCount": len(pending)}, indent=2, ensure_ascii=False))
    else:
        print(f"\n⏭️  Next pending course ({len(pending)} remaining):")
        print(f"   ID:          {course['id']}")
        print(f"   Name:        {course['name']}")
        print(f"   Category:    {course.get('category', '')}")
        print(f"   Hours:       {course.get('estimatedHours', '')}")
        print(f"   Description: {course.get('description', '')}\n")


def _run_prompts_for_course(course_id: str, course_name: str, course_meta=None, force: bool = False):
    if is_course_generated(course_id, Path(COURSES_DIR)) and not force:
        print(
            f"⏭️  Skipping '{course_id}' ({course_name}): already exists in {COURSES_DIR}/{course_id}/ "
            f"(use --force to regenerate)."
        )
        return

    print(f"\n📝 Generating prompts for course: {course_id} ({course_name})")
    count = generate_prompts_for_course(
        course_id=course_id,
        course_name=course_name,
        staging_dir=STAGING_DIR,
    )
    instructions_path = generate_master_instructions(
        course_id=course_id,
        course_name=course_name,
        staging_dir=STAGING_DIR,
        course_meta=course_meta,
    )

    print(f"\n{'=' * 60}")
    print(f"✅ Generated {count} prompt instruction file(s)")
    print(f"📋 Master instructions: {instructions_path}")
    print(f"\n📌 Next step: Read {instructions_path}")
    print(f"   and follow the instructions to generate course data into {STAGING_DIR}/{course_id}/raw/.")
    print(f"{'=' * 60}")


def cmd_prompts(args):
    """Generate prompt files for AI agent to read."""
    if args.next:
        pending = get_pending_courses(Path(CONSTANTS_FILE), Path(COURSES_DIR))
        if not pending:
            print("🎉 All courses in constants.dart already exist in v1/courses/. Nothing to generate.")
            return
        course = pending[0]
        _run_prompts_for_course(
            course_id=course["id"],
            course_name=course["name"],
            course_meta=course,
            force=args.force,
        )
        return

    if not args.course_id:
        print("❌ Specify course_id or use --next")
        sys.exit(1)

    course_id = args.course_id
    course_meta = None
    try:
        course_meta = get_course_by_id(course_id, Path(CONSTANTS_FILE))
    except FileNotFoundError:
        course_meta = None

    course_name = args.course_name
    if not course_name:
        if course_meta:
            course_name = course_meta["name"]
        else:
            print(
                f"❌ Course Name omitted and '{course_id}' was not found in {CONSTANTS_FILE}. "
                f"Provide course_name explicitly."
            )
            sys.exit(1)

    _run_prompts_for_course(
        course_id=course_id,
        course_name=course_name,
        course_meta=course_meta,
        force=args.force,
    )


def cmd_process(args):
    """Process staged AI outputs: validate and merge into v1/courses."""
    course_id = args.course_id
    print(f"\n⚙️ Processing staged outputs for: {course_id}")

    success = process_course(
        course_id=course_id,
        staging_dir=STAGING_DIR,
        output_dir=COURSES_DIR,
        force=args.force,
        clean_staging=args.clean_staging,
    )

    if success:
        print(f"\n✅ Processing complete for {course_id}! Output ready at {COURSES_DIR}/{course_id}/")
    else:
        print("\n❌ Processing failed. Rectify the errors listed above and re-run process.")
        sys.exit(1)


def _print_report_details(report, max_warnings: int = 10):
    if report.errors:
        for idx, err in enumerate(report.errors, 1):
            print(f"     {idx}. [ERROR] {err}")
    if report.warnings:
        for idx, warn in enumerate(report.warnings[:max_warnings], 1):
            print(f"     {idx}. [WARN]  {warn}")
        if len(report.warnings) > max_warnings:
            print(f"     ... and {len(report.warnings) - max_warnings} more formatting warning(s).")


def cmd_validate(args):
    """Validate an existing course or all courses."""
    courses_to_validate = []
    is_all = getattr(args, "all", False)

    if is_all:
        courses_dir = Path(COURSES_DIR)
        if courses_dir.exists():
            for d in sorted(courses_dir.iterdir()):
                if d.is_dir():
                    courses_to_validate.append(d.name)
        if not courses_to_validate:
            print(f"❌ No courses found in {COURSES_DIR}")
            sys.exit(1)
    else:
        if not args.course_id:
            print("❌ Specify a course_id or use --all")
            sys.exit(1)
        courses_to_validate = [args.course_id]

    strict_format = True if (not is_all or args.strict) else False

    total_errors = 0
    total_warnings = 0
    print(f"\n{'=' * 60}")
    print(f"VALIDATION SUMMARY (strict_format={strict_format})")
    print(f"{'=' * 60}")

    for course_id in courses_to_validate:
        course_path = Path(COURSES_DIR) / course_id

        if not course_path.exists():
            print(f"  ❌ {course_id}: Course not found")
            total_errors += 1
            continue

        report = validate_course(
            course_path,
            course_id,
            strict_missing=True,
            strict_format=strict_format,
        )

        if report.has_errors():
            print(f"  ❌ {course_id}: Failed with {len(report.errors)} error(s)")
            _print_report_details(report)
            total_errors += len(report.errors)
            total_warnings += len(report.warnings)
        elif report.has_warnings():
            print(f"  ⚠️  {course_id}: Passed schema checks ({len(report.warnings)} formatting warning(s))")
            _print_report_details(report)
            total_warnings += len(report.warnings)
        else:
            print(f"  ✅ {course_id}: Passed")

    if total_errors > 0:
        print(f"\n❌ Validation failed with {total_errors} total error(s) and {total_warnings} warning(s).")
        sys.exit(1)
    else:
        print(f"\n✅ All validations passed! ({total_warnings} warning(s))")


def cmd_validate_raw(args):
    """Validate raw AI outputs in the staging directory."""
    course_id = args.course_id
    raw_path = Path(STAGING_DIR) / course_id / "raw"

    if not raw_path.exists():
        print(f"❌ Raw directory not found: {raw_path}")
        sys.exit(1)

    strict_missing = getattr(args, "strict_missing", False)
    mode = "STRICT COMPLETE" if strict_missing else "INCREMENTAL"
    print(f"🔍 Validating RAW course data ({mode}): {course_id}")
    report = validate_course(
        raw_path,
        course_id,
        strict_missing=strict_missing,
        strict_format=True,
    )

    if report.has_errors():
        print(f"\n❌ Raw validation failed with {len(report.errors)} error(s):")
        for idx, err in enumerate(report.errors, 1):
            print(f"  {idx}. {err}")
        sys.exit(1)
    else:
        print("\n✅ Raw validation passed! All checked schemas and rules look good.")


def cmd_status(args):
    """Show status of course generation."""
    if getattr(args, "all", False):
        cmd_queue(argparse.Namespace(limit=None, json=False, include_completed=True))
        return

    if not args.course_id:
        print("❌ Specify a course_id or use --all")
        sys.exit(1)

    course_id = args.course_id
    staging = Path(STAGING_DIR) / course_id
    output_dir = Path(COURSES_DIR) / course_id

    print(f"\n📦 Course: {course_id}")

    prompts_dir = staging / "prompts"
    prompt_count = len(list(prompts_dir.glob("*.txt"))) if prompts_dir.exists() else 0

    raw_dir = staging / "raw"
    raw_count = len(list(raw_dir.glob("**/*.json"))) if raw_dir.exists() else 0

    has_output = output_dir.exists() and (output_dir / "chapters.json").exists()

    if has_output:
        status = "✅ Done (exists in v1/courses/)"
    elif output_dir.exists():
        status = "⚠️ Output folder exists without chapters.json"
    elif raw_count > 0:
        status = "🔄 Ready to process"
    elif prompt_count > 0:
        status = "📝 Prompts ready"
    else:
        status = "⬜ Not started"

    print(f"Prompts Generated: {prompt_count}")
    print(f"Raw Files Generated: {raw_count}")
    print(f"Status: {status}\n")


def cmd_clean(args):
    """Delete the staging folder cleanly."""
    staging_root = Path(STAGING_DIR)
    if args.course_id:
        target = staging_root / args.course_id
    else:
        target = staging_root

    if target.exists():
        shutil.rmtree(target)
        print(f"🧹 Deleted {target}")
    else:
        print(f"ℹ️ Nothing to clean: {target} does not exist.")


def main():
    parser = argparse.ArgumentParser(
        description="PsychLearno Course Generation Pipeline",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # queue / pending
    p_queue = subparsers.add_parser(
        "queue",
        aliases=["pending"],
        help="List courses from constants.dart skipping those already in v1/courses/",
    )
    p_queue.add_argument("--limit", type=int, default=None, help="Limit number of pending courses printed")
    p_queue.add_argument("--include-completed", action="store_true", help="Also list completed/skipped courses")
    p_queue.add_argument("--json", action="store_true", help="Output JSON")

    # next
    p_next = subparsers.add_parser("next", help="Get the next pending course from constants.dart")
    p_next.add_argument("--prompts", action="store_true", help="Immediately generate prompts for the next course")
    p_next.add_argument("--force", action="store_true", help="Force prompt regeneration")
    p_next.add_argument("--json", action="store_true", help="Output JSON")

    # prompts
    p_prompts = subparsers.add_parser("prompts", help="Generate AI prompt files")
    p_prompts.add_argument("course_id", nargs="?", help="Target Course ID (e.g. 'psychology_of_emotions')")
    p_prompts.add_argument("course_name", nargs="?", help="Target Course Name (auto-resolved from constants.dart if omitted)")
    p_prompts.add_argument("--next", action="store_true", help="Generate prompts for next pending course in constants.dart")
    p_prompts.add_argument("--force", action="store_true", help="Regenerate even if course already exists in v1/courses/")

    # process
    p_process = subparsers.add_parser("process", help="Process staged AI outputs")
    p_process.add_argument("course_id", help="Target Course ID")
    p_process.add_argument("--force", action="store_true", help="Overwrite existing course in v1/courses/")
    p_process.add_argument("--clean-staging", action="store_true", help="Delete staging/ folder after successful processing")

    # validate
    p_validate = subparsers.add_parser("validate", help="Validate an existing course")
    p_validate.add_argument("course_id", nargs="?", help="Target Course ID")
    p_validate.add_argument("--all", action="store_true", help="Validate all courses")
    p_validate.add_argument("--strict", action="store_true", help="Treat formatting warnings as errors in --all mode")

    # validate-raw
    p_validate_raw = subparsers.add_parser("validate-raw", help="Validate raw AI output in staging")
    p_validate_raw.add_argument("course_id", help="Target Course ID")
    p_validate_raw.add_argument("--strict-missing", action="store_true", help="Fail if any required course file is still missing")

    # status
    p_status = subparsers.add_parser("status", help="Show course generation status")
    p_status.add_argument("course_id", nargs="?", help="Target Course ID")
    p_status.add_argument("--all", action="store_true", help="Show queue overview for all courses")

    # clean
    p_clean = subparsers.add_parser("clean", help="Delete staging directory")
    p_clean.add_argument("course_id", nargs="?", help="Optional single course subfolder inside staging/")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    if args.command in ("queue", "pending"):
        cmd_queue(args)
    elif args.command == "next":
        cmd_next(args)
    elif args.command == "prompts":
        cmd_prompts(args)
    elif args.command == "process":
        cmd_process(args)
    elif args.command == "validate":
        cmd_validate(args)
    elif args.command == "validate-raw":
        cmd_validate_raw(args)
    elif args.command == "status":
        cmd_status(args)
    elif args.command == "clean":
        cmd_clean(args)


if __name__ == "__main__":
    main()
