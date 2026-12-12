import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Set

VALID_SLIDE_TYPES = {"text", "tip", "warning", "quiz", "exercise"}
VALID_QUESTION_TYPES = {"multiple_choice", "true_false"}
VALID_SIDE_QUEST_TYPES = {"case_study", "scenario_analysis", "speed"}
VALID_PROJECT_DIFFICULTIES = {"Beginner", "Intermediate", "Advanced"}

PLACEHOLDER_TOKENS = ("COURSE_NAME", "[course_id]", "[course_name]", "{NUMBER}")

_LATEX_CMD_RE = re.compile(r"(\$\$|\\frac\b|\\mathbf\b|\\mathbb\b|\\text\{|\\sum\b|\\Delta\b)")
_INLINE_MATH_RE = re.compile(
    r"(?<!\$)\$(?!\s)(?![\d,.]+(?:\b|\s))[A-Za-z\\][^$\n]{0,80}(?<!\s)\$(?!\$)"
)


class ValidationReport:
    """Collects blocking validation errors and non-blocking warnings."""

    def __init__(self):
        self.errors: List[str] = []
        self.warnings: List[str] = []

    def add_error(self, msg: str):
        self.errors.append(msg)

    def add_warning(self, msg: str):
        self.warnings.append(msg)

    def has_errors(self) -> bool:
        return len(self.errors) > 0

    def has_warnings(self) -> bool:
        return len(self.warnings) > 0


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _iter_strings(obj: Any, path: str = ""):
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            next_path = f"{path}.{k}" if path else str(k)
            yield from _iter_strings(v, next_path)
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            yield from _iter_strings(item, f"{path}[{idx}]")


def _has_codeblock_table(text: str) -> bool:
    in_cb = False
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            in_cb = not in_cb
        elif in_cb and stripped.startswith("|") and "|" in stripped[1:]:
            return True
    return False


def _check_text_formatting(
    data: Any,
    file_path: Path,
    report: ValidationReport,
    strict_format: bool,
):
    """Check for unreplaced placeholders, forbidden LaTeX, and codeblock-wrapped tables."""
    for field_path, text in _iter_strings(data):
        loc = f"{file_path} ({field_path})" if field_path else str(file_path)

        for token in PLACEHOLDER_TOKENS:
            if token in text:
                report.add_error(
                    f"{loc}: Unreplaced template placeholder '{token}' found. Replace with actual value."
                )

        latex_match = _LATEX_CMD_RE.search(text) or _INLINE_MATH_RE.search(text)
        if latex_match:
            msg = (
                f"{loc}: Forbidden LaTeX math formatting '{latex_match.group(0)}' found. "
                f"Use plain Unicode/Markdown instead of LaTeX."
            )
            if strict_format:
                report.add_error(msg)
            else:
                report.add_warning(msg)

        if _has_codeblock_table(text):
            msg = (
                f"{loc}: Markdown table wrapped inside ``` code block. "
                f"Use standard Markdown table syntax outside code blocks."
            )
            if strict_format:
                report.add_error(msg)
            else:
                report.add_warning(msg)


def validate_json_file(
    file_path: Path,
    report: ValidationReport,
    strict_missing: bool = True,
    strict_format: bool = True,
    checked_files: Optional[Set[Path]] = None,
) -> Any:
    """Load and parse JSON, recording missing-file or syntax errors and format checks."""
    if not file_path.exists():
        if strict_missing:
            report.add_error(f"Missing required file: {file_path}")
        return None

    resolved = file_path.resolve()
    already_checked = checked_files is not None and resolved in checked_files
    if checked_files is not None:
        checked_files.add(resolved)

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        if not already_checked:
            report.add_error(f"Invalid JSON in {file_path}: {e}")
        return None

    if not already_checked:
        _check_text_formatting(data, file_path, report, strict_format=strict_format)
    return data


def check_required_keys(
    data: Any,
    required_keys: List[str],
    file_path: Path,
    report: ValidationReport,
    context: str = "",
) -> bool:
    """Ensure data is a dict containing every key in required_keys."""
    prefix = f"{file_path}: {context}" if context else str(file_path)
    if not isinstance(data, dict):
        report.add_error(f"{prefix} should be a JSON object")
        return False

    missing_keys = [k for k in required_keys if k not in data]
    if missing_keys:
        report.add_error(f"{prefix} missing required key(s) {missing_keys}")
        return False
    return True


def _check_non_empty_str(
    data: Dict[str, Any],
    key: str,
    file_path: Path,
    report: ValidationReport,
    context: str,
) -> bool:
    val = data.get(key)
    if not isinstance(val, str) or not val.strip():
        report.add_error(f"{file_path}: {context} '{key}' must be a non-empty string")
        return False
    return True


def _check_int_range(
    data: Dict[str, Any],
    key: str,
    file_path: Path,
    report: ValidationReport,
    context: str,
    min_val: int = 1,
    max_val: Optional[int] = None,
) -> bool:
    val = data.get(key)
    if not _is_int(val) or val < min_val or (max_val is not None and val > max_val):
        bound = f"{min_val}..{max_val}" if max_val is not None else f">= {min_val}"
        report.add_error(
            f"{file_path}: {context} '{key}' must be an integer ({bound}), got {val!r}"
        )
        return False
    return True


def _check_non_empty_str_list(
    data: Dict[str, Any],
    key: str,
    file_path: Path,
    report: ValidationReport,
    context: str,
):
    val = data.get(key)
    if not isinstance(val, list) or len(val) == 0:
        report.add_error(f"{file_path}: {context} '{key}' must be a non-empty list of strings")
        return
    for idx, item in enumerate(val):
        if not isinstance(item, str) or not item.strip():
            report.add_error(
                f"{file_path}: {context} '{key}[{idx}]' must be a non-empty string"
            )


def _validate_question(
    q: Any,
    file_path: Path,
    report: ValidationReport,
    context: str,
    require_difficulty: bool = True,
) -> Optional[str]:
    req_keys = ["id", "type", "question", "options", "explanation", "xpReward"]
    if require_difficulty:
        req_keys.append("difficulty")

    if not check_required_keys(q, req_keys, file_path, report, context):
        return None

    q_id_ok = _check_non_empty_str(q, "id", file_path, report, context)
    q_id = q["id"] if q_id_ok else None

    _check_non_empty_str(q, "question", file_path, report, context)
    _check_non_empty_str(q, "explanation", file_path, report, context)
    _check_int_range(q, "xpReward", file_path, report, context, min_val=1)
    if require_difficulty:
        _check_int_range(q, "difficulty", file_path, report, context, min_val=1, max_val=3)

    q_type = q.get("type")
    if q_type not in VALID_QUESTION_TYPES:
        report.add_error(
            f"{file_path}: {context} invalid question type '{q_type}' "
            f"(expected one of {sorted(VALID_QUESTION_TYPES)})"
        )
        return q_id

    options = q.get("options")
    if not isinstance(options, list):
        report.add_error(f"{file_path}: {context} 'options' must be a list")
        return q_id

    if q_type == "true_false" and len(options) == 0:
        is_true = q.get("isTrue")
        if not isinstance(is_true, bool):
            report.add_error(
                f"{file_path}: {context} true_false question with empty 'options' requires boolean 'isTrue'"
            )
        else:
            corr = str(q.get("correctAnswer", "")).strip().lower()
            expected = "true" if is_true else "false"
            if corr != expected:
                report.add_error(
                    f"{file_path}: {context} 'correctAnswer' ({q.get('correctAnswer')!r}) "
                    f"does not match 'isTrue' ({is_true})"
                )
        return q_id

    if len(options) < 2:
        report.add_error(f"{file_path}: {context} must have at least 2 options, got {len(options)}")
        return q_id

    seen_opt_ids: Set[str] = set()
    correct_count = 0
    for k, opt in enumerate(options):
        opt_ctx = f"{context} Option {k}"
        if not check_required_keys(opt, ["id", "text", "isCorrect"], file_path, report, opt_ctx):
            continue
        if _check_non_empty_str(opt, "id", file_path, report, opt_ctx):
            if opt["id"] in seen_opt_ids:
                report.add_error(f"{file_path}: {opt_ctx} duplicate option id '{opt['id']}'")
            seen_opt_ids.add(opt["id"])
        _check_non_empty_str(opt, "text", file_path, report, opt_ctx)
        if not isinstance(opt["isCorrect"], bool):
            report.add_error(f"{file_path}: {opt_ctx} 'isCorrect' must be a boolean")
        elif opt["isCorrect"]:
            correct_count += 1

    if correct_count != 1:
        report.add_error(
            f"{file_path}: {context} must have exactly 1 option with 'isCorrect': true, found {correct_count}"
        )

    return q_id


def _validate_chapters(
    course_dir: Path,
    course_id: str,
    report: ValidationReport,
    strict_missing: bool,
    strict_format: bool,
    checked_files: Set[Path],
) -> List[Dict[str, Any]]:
    chapters_file = course_dir / "chapters.json"
    chapters_data = validate_json_file(
        chapters_file,
        report,
        strict_missing=strict_missing,
        strict_format=strict_format,
        checked_files=checked_files,
    )
    if not chapters_data:
        return []

    if not isinstance(chapters_data, dict) or not isinstance(chapters_data.get("chapters"), list):
        report.add_error(f"{chapters_file}: must contain a 'chapters' array")
        return []

    chapters = chapters_data["chapters"]
    if len(chapters) == 0:
        report.add_error(f"{chapters_file}: 'chapters' array cannot be empty")
        return []

    if strict_missing and not (8 <= len(chapters) <= 15):
        report.add_error(
            f"{chapters_file}: expected 8-15 chapters, found {len(chapters)}"
        )

    seen_ch_ids: Set[str] = set()
    valid_chapters: List[Dict[str, Any]] = []
    req_keys = [
        "id",
        "languageId",
        "title",
        "description",
        "lessonsCount",
        "quizQuestionsCount",
        "xpReward",
        "iconEmoji",
    ]

    for i, ch in enumerate(chapters):
        ctx = f"Chapter {i}"
        if not check_required_keys(ch, req_keys, chapters_file, report, ctx):
            continue
        _check_non_empty_str(ch, "id", chapters_file, report, ctx)
        _check_non_empty_str(ch, "title", chapters_file, report, ctx)
        _check_non_empty_str(ch, "description", chapters_file, report, ctx)
        _check_non_empty_str(ch, "iconEmoji", chapters_file, report, ctx)
        _check_int_range(ch, "lessonsCount", chapters_file, report, ctx, min_val=1)
        _check_int_range(ch, "quizQuestionsCount", chapters_file, report, ctx, min_val=20)
        _check_int_range(ch, "xpReward", chapters_file, report, ctx, min_val=1)

        ch_id = ch["id"]
        if ch_id in seen_ch_ids:
            report.add_error(f"{chapters_file}: duplicate chapter id '{ch_id}'")
        seen_ch_ids.add(ch_id)

        expected_id = f"ch_{i + 1}"
        if ch_id != expected_id:
            report.add_error(
                f"{chapters_file}: {ctx} id '{ch_id}' should be sequential '{expected_id}'"
            )

        if ch["languageId"] != course_id:
            report.add_error(
                f"{chapters_file}: Chapter '{ch_id}' has languageId '{ch['languageId']}', expected '{course_id}'"
            )

        valid_chapters.append(ch)

    return valid_chapters


def _validate_lessons_and_tasks(
    course_dir: Path,
    chapters: List[Dict[str, Any]],
    report: ValidationReport,
    strict_missing: bool,
    strict_format: bool,
    checked_files: Set[Path],
):
    lessons_dir = course_dir / "lessons"
    for ch in chapters:
        ch_id = ch["id"]
        ch_lesson_dir = lessons_dir / ch_id
        index_file = ch_lesson_dir / "index.json"

        index_data = validate_json_file(
            index_file,
            report,
            strict_missing=strict_missing,
            strict_format=strict_format,
            checked_files=checked_files,
        )

        lesson_entries: List[Dict[str, Any]] = []
        if index_data is not None:
            if not isinstance(index_data, dict) or not isinstance(index_data.get("lessons"), list):
                report.add_error(f"{index_file}: must contain a 'lessons' array")
            else:
                lessons_list = index_data["lessons"]
                if len(lessons_list) == 0:
                    report.add_error(f"{index_file}: 'lessons' array cannot be empty")
                if _is_int(ch.get("lessonsCount")) and len(lessons_list) != ch["lessonsCount"]:
                    report.add_error(
                        f"{index_file}: contains {len(lessons_list)} lessons, but chapters.json declares lessonsCount={ch['lessonsCount']}"
                    )

                seen_l_ids: Set[str] = set()
                for i, l_entry in enumerate(lessons_list):
                    l_ctx = f"Lesson {i} in {ch_id}"
                    if not check_required_keys(
                        l_entry,
                        ["id", "title", "description", "xpReward", "estimatedMinutes", "section"],
                        index_file,
                        report,
                        l_ctx,
                    ):
                        continue
                    _check_non_empty_str(l_entry, "id", index_file, report, l_ctx)
                    _check_non_empty_str(l_entry, "title", index_file, report, l_ctx)
                    _check_non_empty_str(l_entry, "description", index_file, report, l_ctx)
                    _check_non_empty_str(l_entry, "section", index_file, report, l_ctx)
                    _check_int_range(l_entry, "xpReward", index_file, report, l_ctx, min_val=1)
                    _check_int_range(l_entry, "estimatedMinutes", index_file, report, l_ctx, min_val=1)

                    l_id = l_entry["id"]
                    if l_id in seen_l_ids:
                        report.add_error(f"{index_file}: duplicate lesson id '{l_id}'")
                    seen_l_ids.add(l_id)
                    lesson_entries.append(l_entry)

        for l_entry in lesson_entries:
            l_id = l_entry["id"]
            l_file = ch_lesson_dir / f"{l_id}.json"
            l_data = validate_json_file(
                l_file,
                report,
                strict_missing=strict_missing,
                strict_format=strict_format,
                checked_files=checked_files,
            )
            if not l_data:
                continue

            if not check_required_keys(
                l_data,
                ["id", "chapterId", "title", "description", "xpReward", "estimatedMinutes", "section", "slides"],
                l_file,
                report,
            ):
                continue

            if l_data["id"] != l_id:
                report.add_error(f"{l_file}: id '{l_data['id']}' does not match filename '{l_id}'")
            if l_data["chapterId"] != ch_id:
                report.add_error(
                    f"{l_file}: chapterId '{l_data['chapterId']}' does not match '{ch_id}'"
                )
            if l_data["title"] != l_entry["title"]:
                report.add_error(
                    f"{l_file}: title '{l_data['title']}' does not match index.json title '{l_entry['title']}'"
                )
            _check_non_empty_str(l_data, "description", l_file, report, "Lesson")
            _check_non_empty_str(l_data, "section", l_file, report, "Lesson")
            _check_int_range(l_data, "xpReward", l_file, report, "Lesson", min_val=1)
            _check_int_range(l_data, "estimatedMinutes", l_file, report, "Lesson", min_val=1)

            slides = l_data.get("slides")
            if not isinstance(slides, list) or len(slides) == 0:
                report.add_error(f"{l_file}: 'slides' must be a non-empty array")
                continue

            seen_slide_ids: Set[str] = set()
            seen_quiz_ids: Set[str] = set()
            quiz_slide_count = 0

            for j, slide in enumerate(slides):
                s_ctx = f"Slide {j}"
                if not check_required_keys(slide, ["id", "type", "title", "content"], l_file, report, s_ctx):
                    continue

                if _check_non_empty_str(slide, "id", l_file, report, s_ctx):
                    if slide["id"] in seen_slide_ids:
                        report.add_error(f"{l_file}: {s_ctx} duplicate slide id '{slide['id']}'")
                    seen_slide_ids.add(slide["id"])

                _check_non_empty_str(slide, "title", l_file, report, s_ctx)
                s_type = slide.get("type")
                if s_type not in VALID_SLIDE_TYPES:
                    report.add_error(
                        f"{l_file}: {s_ctx} invalid slide type '{s_type}' "
                        f"(expected one of {sorted(VALID_SLIDE_TYPES)})"
                    )
                    continue

                if s_type == "quiz":
                    quiz_slide_count += 1
                    if "quizData" not in slide or not isinstance(slide["quizData"], dict):
                        report.add_error(f"{l_file}: {s_ctx} (type='quiz') missing 'quizData' object")
                    else:
                        qd_id = _validate_question(
                            slide["quizData"],
                            l_file,
                            report,
                            f"{s_ctx} quizData",
                            require_difficulty=False,
                        )
                        if qd_id:
                            if qd_id in seen_quiz_ids:
                                report.add_error(f"{l_file}: {s_ctx} duplicate quizData id '{qd_id}'")
                            seen_quiz_ids.add(qd_id)
                else:
                    if not isinstance(slide.get("content"), str) or not slide["content"].strip():
                        report.add_error(
                            f"{l_file}: {s_ctx} (type='{s_type}') must have non-empty 'content'"
                        )

            if quiz_slide_count == 0:
                report.add_error(
                    f"{l_file}: lesson must contain at least 1 interleaved 'quiz' slide"
                )

        # Tasks validation
        tasks_file = ch_lesson_dir / "tasks.json"
        if tasks_file.exists() or strict_missing:
            tasks_data = validate_json_file(
                tasks_file,
                report,
                strict_missing=strict_missing,
                strict_format=strict_format,
                checked_files=checked_files,
            )
            if tasks_data is not None:
                if not isinstance(tasks_data, dict) or not isinstance(tasks_data.get("tasks"), list):
                    report.add_error(f"{tasks_file}: must contain a 'tasks' array")
                elif len(tasks_data["tasks"]) == 0:
                    report.add_error(f"{tasks_file}: 'tasks' array cannot be empty")
                else:
                    seen_task_ids: Set[str] = set()
                    for j, t in enumerate(tasks_data["tasks"]):
                        t_ctx = f"Task {j}"
                        if not check_required_keys(
                            t, ["id", "title", "description", "estimatedMinutes"], tasks_file, report, t_ctx
                        ):
                            continue
                        _check_non_empty_str(t, "id", tasks_file, report, t_ctx)
                        _check_non_empty_str(t, "title", tasks_file, report, t_ctx)
                        _check_non_empty_str(t, "description", tasks_file, report, t_ctx)
                        _check_int_range(t, "estimatedMinutes", tasks_file, report, t_ctx, min_val=1)

                        t_id = t["id"]
                        if t_id in seen_task_ids:
                            report.add_error(f"{tasks_file}: duplicate task id '{t_id}'")
                        seen_task_ids.add(t_id)

                        t_file = ch_lesson_dir / "tasks" / f"{t_id}.json"
                        t_detail = validate_json_file(
                            t_file,
                            report,
                            strict_missing=strict_missing,
                            strict_format=strict_format,
                            checked_files=checked_files,
                        )
                        if t_detail:
                            if check_required_keys(
                                t_detail,
                                ["id", "chapterId", "title", "description", "estimatedMinutes", "problemStatement", "hints"],
                                t_file,
                                report,
                            ):
                                if t_detail["id"] != t_id:
                                    report.add_error(
                                        f"{t_file}: id '{t_detail['id']}' does not match '{t_id}'"
                                    )
                                if t_detail["chapterId"] != ch_id:
                                    report.add_error(
                                        f"{t_file}: chapterId '{t_detail['chapterId']}' does not match '{ch_id}'"
                                    )
                                if t_detail["title"] != t["title"]:
                                    report.add_error(
                                        f"{t_file}: title '{t_detail['title']}' does not match tasks.json title '{t['title']}'"
                                    )
                                _check_non_empty_str(t_detail, "description", t_file, report, "Task")
                                _check_non_empty_str(t_detail, "problemStatement", t_file, report, "Task")
                                _check_int_range(t_detail, "estimatedMinutes", t_file, report, "Task", min_val=1)
                                _check_non_empty_str_list(t_detail, "hints", t_file, report, "Task")


def _validate_quizzes(
    course_dir: Path,
    chapters: List[Dict[str, Any]],
    report: ValidationReport,
    strict_missing: bool,
    strict_format: bool,
    checked_files: Set[Path],
):
    quizzes_dir = course_dir / "quizzes"
    for ch in chapters:
        ch_id = ch["id"]
        quiz_file = quizzes_dir / f"{ch_id}.json"
        quiz_data = validate_json_file(
            quiz_file,
            report,
            strict_missing=strict_missing,
            strict_format=strict_format,
            checked_files=checked_files,
        )
        if not quiz_data:
            continue

        if not check_required_keys(
            quiz_data,
            ["id", "chapterId", "title", "description", "passingScore", "xpReward", "questions"],
            quiz_file,
            report,
        ):
            continue

        expected_quiz_id = f"quiz_{ch_id}"
        if quiz_data["id"] != expected_quiz_id:
            report.add_error(
                f"{quiz_file}: id '{quiz_data['id']}' should be '{expected_quiz_id}'"
            )
        if quiz_data["chapterId"] != ch_id:
            report.add_error(
                f"{quiz_file}: chapterId '{quiz_data['chapterId']}' does not match '{ch_id}'"
            )
        _check_non_empty_str(quiz_data, "title", quiz_file, report, "Quiz")
        _check_non_empty_str(quiz_data, "description", quiz_file, report, "Quiz")
        _check_int_range(quiz_data, "passingScore", quiz_file, report, "Quiz", min_val=1, max_val=100)
        _check_int_range(quiz_data, "xpReward", quiz_file, report, "Quiz", min_val=1)

        questions = quiz_data.get("questions")
        if not isinstance(questions, list):
            report.add_error(f"{quiz_file}: 'questions' must be a list")
            continue

        if len(questions) < 20:
            report.add_error(
                f"{quiz_file}: expected at least 20 questions, found {len(questions)}"
            )
        if _is_int(ch.get("quizQuestionsCount")) and len(questions) != ch["quizQuestionsCount"]:
            report.add_error(
                f"{quiz_file}: contains {len(questions)} questions, but chapters.json declares quizQuestionsCount={ch['quizQuestionsCount']}"
            )

        seen_q_ids: Set[str] = set()
        for j, q in enumerate(questions):
            q_id = _validate_question(
                q, quiz_file, report, f"Question {j}", require_difficulty=True
            )
            if q_id:
                if q_id in seen_q_ids:
                    report.add_error(f"{quiz_file}: Question {j} duplicate question id '{q_id}'")
                seen_q_ids.add(q_id)


def _validate_side_quests(
    course_dir: Path,
    chapters_count: int,
    report: ValidationReport,
    strict_missing: bool,
    strict_format: bool,
    checked_files: Set[Path],
):
    sq_file = course_dir / "side_quests.json"
    if not sq_file.exists() and not strict_missing:
        return

    sq_data = validate_json_file(
        sq_file,
        report,
        strict_missing=strict_missing,
        strict_format=strict_format,
        checked_files=checked_files,
    )
    if sq_data is None:
        return

    if not isinstance(sq_data, list) or len(sq_data) == 0:
        report.add_error(f"{sq_file}: must be a non-empty JSON Array")
        return

    seen_sq_ids: Set[str] = set()
    for i, sq in enumerate(sq_data):
        sq_ctx = f"Side Quest {i}"
        if not check_required_keys(
            sq, ["id", "title", "triggerChapterIndex", "metadata"], sq_file, report, sq_ctx
        ):
            continue
        _check_non_empty_str(sq, "id", sq_file, report, sq_ctx)
        _check_non_empty_str(sq, "title", sq_file, report, sq_ctx)

        if chapters_count > 0:
            _check_int_range(
                sq,
                "triggerChapterIndex",
                sq_file,
                report,
                sq_ctx,
                min_val=0,
                max_val=chapters_count - 1,
            )
        else:
            _check_int_range(sq, "triggerChapterIndex", sq_file, report, sq_ctx, min_val=0)

        meta = sq.get("metadata")
        sq_type = meta.get("type") if isinstance(meta, dict) else None
        if sq_type not in VALID_SIDE_QUEST_TYPES:
            report.add_error(
                f"{sq_file}: {sq_ctx} metadata.type '{sq_type}' must be one of {sorted(VALID_SIDE_QUEST_TYPES)}"
            )

        sq_id = sq["id"]
        if sq_id in seen_sq_ids:
            report.add_error(f"{sq_file}: duplicate side quest id '{sq_id}'")
        seen_sq_ids.add(sq_id)

        sq_detail_file = course_dir / "side_quests" / f"{sq_id}.json"
        sq_detail = validate_json_file(
            sq_detail_file,
            report,
            strict_missing=strict_missing,
            strict_format=strict_format,
            checked_files=checked_files,
        )
        if not sq_detail:
            continue

        if not check_required_keys(
            sq_detail,
            ["id", "title", "triggerChapterIndex", "metadata", "questions"],
            sq_detail_file,
            report,
        ):
            continue

        if sq_detail["id"] != sq_id:
            report.add_error(f"{sq_detail_file}: id '{sq_detail['id']}' does not match '{sq_id}'")
        if sq_detail["title"] != sq["title"]:
            report.add_error(
                f"{sq_detail_file}: title '{sq_detail['title']}' does not match manifest title '{sq['title']}'"
            )
        if sq_detail["triggerChapterIndex"] != sq["triggerChapterIndex"]:
            report.add_error(
                f"{sq_detail_file}: triggerChapterIndex {sq_detail['triggerChapterIndex']} "
                f"does not match manifest {sq['triggerChapterIndex']}"
            )
        det_type = (
            sq_detail["metadata"].get("type")
            if isinstance(sq_detail.get("metadata"), dict)
            else None
        )
        if det_type != sq_type:
            report.add_error(
                f"{sq_detail_file}: metadata.type '{det_type}' does not match manifest '{sq_type}'"
            )

        questions = sq_detail.get("questions")
        if not isinstance(questions, list):
            report.add_error(f"{sq_detail_file}: 'questions' must be a list")
            continue
        if len(questions) < 5:
            report.add_error(
                f"{sq_detail_file}: expected at least 5 questions, found {len(questions)}"
            )

        seen_q_ids: Set[str] = set()
        for j, q in enumerate(questions):
            q_id = _validate_question(
                q, sq_detail_file, report, f"Question {j}", require_difficulty=True
            )
            if q_id:
                if q_id in seen_q_ids:
                    report.add_error(
                        f"{sq_detail_file}: Question {j} duplicate question id '{q_id}'"
                    )
                seen_q_ids.add(q_id)


def _validate_projects(
    course_dir: Path,
    report: ValidationReport,
    strict_missing: bool,
    strict_format: bool,
    checked_files: Set[Path],
):
    proj_file = course_dir / "projects.json"
    if not proj_file.exists() and not strict_missing:
        return

    proj_data = validate_json_file(
        proj_file,
        report,
        strict_missing=strict_missing,
        strict_format=strict_format,
        checked_files=checked_files,
    )
    if proj_data is None:
        return

    if not isinstance(proj_data, dict) or not isinstance(proj_data.get("projects"), list):
        report.add_error(f"{proj_file}: must contain a 'projects' array")
        return

    projects = proj_data["projects"]
    min_projects = 2 if strict_missing else 1
    if len(projects) < min_projects:
        report.add_error(
            f"{proj_file}: expected at least {min_projects} project(s), found {len(projects)}"
        )

    seen_p_ids: Set[str] = set()
    for i, p in enumerate(projects):
        p_ctx = f"Project {i}"
        if not check_required_keys(
            p, ["id", "title", "description", "difficulty", "estimatedHours"], proj_file, report, p_ctx
        ):
            continue
        _check_non_empty_str(p, "id", proj_file, report, p_ctx)
        _check_non_empty_str(p, "title", proj_file, report, p_ctx)
        _check_non_empty_str(p, "description", proj_file, report, p_ctx)
        _check_non_empty_str(p, "estimatedHours", proj_file, report, p_ctx)

        if p.get("difficulty") not in VALID_PROJECT_DIFFICULTIES:
            report.add_error(
                f"{proj_file}: {p_ctx} difficulty '{p.get('difficulty')}' must be one of {sorted(VALID_PROJECT_DIFFICULTIES)}"
            )

        p_id = p["id"]
        if p_id in seen_p_ids:
            report.add_error(f"{proj_file}: duplicate project id '{p_id}'")
        seen_p_ids.add(p_id)

        p_detail_file = course_dir / "projects" / f"{p_id}.json"
        p_detail = validate_json_file(
            p_detail_file,
            report,
            strict_missing=strict_missing,
            strict_format=strict_format,
            checked_files=checked_files,
        )
        if not p_detail:
            continue

        if check_required_keys(
            p_detail,
            [
                "id",
                "title",
                "description",
                "difficulty",
                "estimatedHours",
                "problemStatement",
                "requirements",
                "hints",
            ],
            p_detail_file,
            report,
        ):
            if p_detail["id"] != p_id:
                report.add_error(f"{p_detail_file}: id '{p_detail['id']}' does not match '{p_id}'")
            if p_detail["title"] != p["title"]:
                report.add_error(
                    f"{p_detail_file}: title '{p_detail['title']}' does not match projects.json title '{p['title']}'"
                )
            if p_detail["difficulty"] != p["difficulty"]:
                report.add_error(
                    f"{p_detail_file}: difficulty '{p_detail['difficulty']}' does not match projects.json '{p['difficulty']}'"
                )
            if p_detail["estimatedHours"] != p["estimatedHours"]:
                report.add_error(
                    f"{p_detail_file}: estimatedHours '{p_detail['estimatedHours']}' does not match projects.json '{p['estimatedHours']}'"
                )
            _check_non_empty_str(p_detail, "description", p_detail_file, report, "Project")
            _check_non_empty_str(p_detail, "problemStatement", p_detail_file, report, "Project")
            _check_non_empty_str_list(p_detail, "requirements", p_detail_file, report, "Project")
            _check_non_empty_str_list(p_detail, "hints", p_detail_file, report, "Project")


def validate_course(
    course_dir: Path,
    course_id: str,
    strict_missing: bool = True,
    strict_format: bool = True,
) -> ValidationReport:
    """Validate an entire course directory (raw or processed) against all schema & content rules."""
    report = ValidationReport()
    checked_files: Set[Path] = set()

    if not course_dir.exists():
        report.add_error(f"Course directory not found: {course_dir}")
        return report

    chapters = _validate_chapters(
        course_dir, course_id, report, strict_missing, strict_format, checked_files
    )
    _validate_lessons_and_tasks(
        course_dir, chapters, report, strict_missing, strict_format, checked_files
    )
    _validate_quizzes(
        course_dir, chapters, report, strict_missing, strict_format, checked_files
    )
    _validate_side_quests(
        course_dir, len(chapters), report, strict_missing, strict_format, checked_files
    )
    _validate_projects(
        course_dir, report, strict_missing, strict_format, checked_files
    )

    # Also validate syntax & formatting on any remaining JSON files in course_dir
    for extra_json in sorted(course_dir.rglob("*.json")):
        if extra_json.resolve() not in checked_files:
            validate_json_file(
                extra_json,
                report,
                strict_missing=False,
                strict_format=strict_format,
                checked_files=checked_files,
            )

    return report
