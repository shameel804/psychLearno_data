import re
from pathlib import Path
from typing import Dict, List, Optional

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CONSTANTS_PATH = REPO_ROOT / "constants.dart"
DEFAULT_COURSES_DIR = REPO_ROOT / "v1" / "courses"

_FIELD_RE = re.compile(
    r"'([a-zA-Z0-9_]+)'\s*:\s*(?:'((?:\\.|[^'\\])*)'|(true|false|0x[0-9a-fA-F]+|\d+))",
    re.S,
)


def _unescape_dart_string(value: str) -> str:
    """Unescape Dart single-quoted string escapes such as \\' and \\uXXXX."""
    value = value.replace("\\'", "'").replace('\\"', '"').replace("\\n", "\n")
    value = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), value)
    value = value.replace("\\\\", "\\")
    return value


def _extract_brace_blocks(text: str) -> List[str]:
    """Extract top-level {...} map blocks inside allCourses, ignoring braces inside strings."""
    blocks: List[str] = []
    depth = 0
    block_start = -1
    in_single = False
    in_double = False
    escaped = False
    in_line_comment = False

    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        nxt = text[i + 1] if i + 1 < n else ""

        if in_line_comment:
            if ch == "\n":
                in_line_comment = False
            i += 1
            continue

        if escaped:
            escaped = False
            i += 1
            continue

        if in_single or in_double:
            if ch == "\\":
                escaped = True
            elif in_single and ch == "'":
                in_single = False
            elif in_double and ch == '"':
                in_double = False
            i += 1
            continue

        if ch == "/" and nxt == "/":
            in_line_comment = True
            i += 2
            continue
        if ch == "'":
            in_single = True
            i += 1
            continue
        if ch == '"':
            in_double = True
            i += 1
            continue

        if ch == "{":
            if depth == 0:
                block_start = i + 1
            depth += 1
        elif ch == "}":
            if depth > 0:
                depth -= 1
                if depth == 0 and block_start != -1:
                    blocks.append(text[block_start:i])
                    block_start = -1
        i += 1

    return blocks


def load_all_courses(constants_path: Optional[Path] = None) -> List[Dict]:
    """Parse allCourses from constants.dart into an ordered list of course dicts."""
    path = Path(constants_path) if constants_path else DEFAULT_CONSTANTS_PATH
    if not path.exists():
        raise FileNotFoundError(f"constants.dart not found at {path}")

    text = path.read_text(encoding="utf-8")
    m_all = re.search(r"allCourses\s*=\s*\{(.*)\};\s*$", text, re.S)
    if not m_all:
        raise ValueError(f"Could not find 'allCourses' map in {path}")

    body = m_all.group(1)
    courses: List[Dict] = []

    for block in _extract_brace_blocks(body):
        fields: Dict = {}
        for match in _FIELD_RE.finditer(block):
            key = match.group(1)
            str_val = match.group(2)
            raw_val = match.group(3)
            if str_val is not None:
                fields[key] = _unescape_dart_string(str_val)
            elif raw_val == "true":
                fields[key] = True
            elif raw_val == "false":
                fields[key] = False
            elif raw_val.startswith("0x"):
                fields[key] = raw_val
            else:
                fields[key] = int(raw_val)

        if "id" in fields and "name" in fields:
            courses.append(fields)

    return courses


def get_course_by_id(course_id: str, constants_path: Optional[Path] = None) -> Optional[Dict]:
    """Look up a single course entry from constants.dart by course ID."""
    for course in load_all_courses(constants_path):
        if course["id"] == course_id:
            return course
    return None


def is_course_generated(course_id: str, courses_dir: Optional[Path] = None) -> bool:
    """Return True if the course directory already exists in v1/courses/."""
    base = Path(courses_dir) if courses_dir else DEFAULT_COURSES_DIR
    return (base / course_id).exists()


def get_pending_courses(
    constants_path: Optional[Path] = None,
    courses_dir: Optional[Path] = None,
) -> List[Dict]:
    """Return all courses from constants.dart that do not yet exist in v1/courses/."""
    base = Path(courses_dir) if courses_dir else DEFAULT_COURSES_DIR
    return [
        course
        for course in load_all_courses(constants_path)
        if not (base / course["id"]).exists()
    ]
