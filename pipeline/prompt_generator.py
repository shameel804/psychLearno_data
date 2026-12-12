from pathlib import Path
from typing import Optional

from .course_catalog import REPO_ROOT, get_course_by_id


def generate_prompts_for_course(course_id: str, course_name: str, staging_dir: str) -> int:
    """Generate prompt instruction files for the AI agent."""
    prompts_dir = Path(staging_dir) / course_id / "prompts"
    prompts_dir.mkdir(parents=True, exist_ok=True)

    base_template_path = Path("course_generation_prompt.txt")
    if not base_template_path.exists():
        base_template_path = REPO_ROOT / "course_generation_prompt.txt"
    if not base_template_path.exists():
        print(f"Error: {base_template_path} not found.")
        return 0

    template_content = base_template_path.read_text(encoding="utf-8")

    prompt_content = template_content.replace("COURSE_NAME", course_name)
    prompt_content = prompt_content.replace("Course id:", f"Course id: {course_id}")
    prompt_content = prompt_content.replace("[course_id]", course_id)
    prompt_content = prompt_content.replace("[course_name]", course_name)

    main_prompt_path = prompts_dir / "01_course_generation.txt"
    main_prompt_path.write_text(prompt_content, encoding="utf-8")

    return 1


def generate_master_instructions(
    course_id: str,
    course_name: str,
    staging_dir: str,
    course_meta: Optional[dict] = None,
) -> str:
    """Generate the master instruction file for the AI agent."""
    base_dir = Path(staging_dir) / course_id
    raw_dir = base_dir / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)

    if course_meta is None:
        try:
            course_meta = get_course_by_id(course_id)
        except Exception:
            course_meta = None

    meta_block = ""
    if course_meta:
        category = course_meta.get("category", "")
        description = course_meta.get("description", "")
        hours = course_meta.get("estimatedHours", "")
        meta_block = f"""
## Course Metadata (from `constants.dart`)
- **Category:** {category}
- **Estimated Hours:** {hours}
- **Target Description:** {description}
"""

    instructions_path = base_dir / "INSTRUCTIONS.md"
    content = f"""# Course Generation: {course_name} (`{course_id}`)

You are tasked with generating the full course **{course_name}** (`{course_id}`).
{meta_block}
## Agent Workflow
To ensure accuracy, track your progress and strictly validate every file:
1. **Initialize Task Tracker:** Maintain a checklist inside `staging/{course_id}/task.md` covering Chapters, Lessons & Tasks per chapter, Quizzes, Side Quests, Projects, and Final Validation/Processing.
2. **Update Progress:** Mark each completed chunk `[x]` as you go.
3. **Validate Incrementally & Strictly:** After each logical group of files, run:
   `python3 generate_pipeline.py validate-raw "{course_id}"`
   Before running `process`, run full strict validation:
   `python3 generate_pipeline.py validate-raw "{course_id}" --strict-missing`
4. **Rectify & Report Errors:** If validation returns ANY error:
   - Fix the broken JSON file(s) immediately.
   - Explicitly display in your log/output **(a) what exact error occurred** and **(b) what the AI did to solve it**, then re-run validation until 0 errors remain.
5. **Finalize, Process & Clean Staging:**
   - Run: `python3 generate_pipeline.py process "{course_id}" --clean-staging`
   - Verify final output: `python3 generate_pipeline.py validate "{course_id}"`

## Generation Steps
1. **Read Prompt:** Read every schema and pedagogical rule in `staging/{course_id}/prompts/01_course_generation.txt`.
2. **Generate Continuously:** Follow the rules to generate the entire course without shortcuts or placeholders.
3. **Save Files:** Save all generated JSON files inside `staging/{course_id}/raw/` (e.g. `raw/chapters.json`, `raw/lessons/ch_1/index.json`, `raw/lessons/ch_1/l1.json`, `raw/lessons/ch_1/tasks.json`, `raw/lessons/ch_1/tasks/task1.json`, `raw/quizzes/ch_1.json`, `raw/side_quests.json`, `raw/side_quests/sq_{course_id}_1.json`, `raw/projects.json`, `raw/projects/project1.json`).

**Important Requirements:**
- Every file on disk must be raw valid JSON (never wrap JSON files in markdown code fences).
- Never use LaTeX math formatting (`$$`, `\\frac`, `\\mathbf`, `\\mathbb`, `$x$`, etc.). Use plain Unicode and Markdown.
- Never wrap Markdown tables inside triple-backtick code blocks. Use standard Markdown tables (`| Col | Col |`).
"""
    instructions_path.write_text(content, encoding="utf-8")
    return str(instructions_path)
