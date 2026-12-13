# Course Generation: How to Talk with Friends (`talking_with_friends`)

You are tasked with generating the full course **How to Talk with Friends** (`talking_with_friends`).

## Course Metadata (from `constants.dart`)
- **Category:** Talking to People
- **Estimated Hours:** 12
- **Target Description:** Strengthen friendships through better communication — setting boundaries, being vulnerable, resolving misunderstandings, and maintaining long-term bonds.

## Agent Workflow
To ensure accuracy, track your progress and strictly validate every file:
1. **Initialize Task Tracker:** Maintain a checklist inside `staging/talking_with_friends/task.md` covering Chapters, Lessons & Tasks per chapter, Quizzes, Side Quests, Projects, and Final Validation/Processing.
2. **Update Progress:** Mark each completed chunk `[x]` as you go.
3. **Validate Incrementally & Strictly:** After each logical group of files, run:
   `python3 generate_pipeline.py validate-raw "talking_with_friends"`
   Before running `process`, run full strict validation:
   `python3 generate_pipeline.py validate-raw "talking_with_friends" --strict-missing`
4. **Rectify & Report Errors:** If validation returns ANY error:
   - Fix the broken JSON file(s) immediately.
   - Explicitly display in your log/output **(a) what exact error occurred** and **(b) what the AI did to solve it**, then re-run validation until 0 errors remain.
5. **Finalize, Process & Clean Staging:**
   - Run: `python3 generate_pipeline.py process "talking_with_friends" --clean-staging`
   - Verify final output: `python3 generate_pipeline.py validate "talking_with_friends"`

## Generation Steps
1. **Read Prompt:** Read every schema and pedagogical rule in `staging/talking_with_friends/prompts/01_course_generation.txt`.
2. **Generate Continuously:** Follow the rules to generate the entire course without shortcuts or placeholders.
3. **Save Files:** Save all generated JSON files inside `staging/talking_with_friends/raw/` (e.g. `raw/chapters.json`, `raw/lessons/ch_1/index.json`, `raw/lessons/ch_1/l1.json`, `raw/lessons/ch_1/tasks.json`, `raw/lessons/ch_1/tasks/task1.json`, `raw/quizzes/ch_1.json`, `raw/side_quests.json`, `raw/side_quests/sq_talking_with_friends_1.json`, `raw/projects.json`, `raw/projects/project1.json`).

**Important Requirements:**
- Every file on disk must be raw valid JSON (never wrap JSON files in markdown code fences).
- Never use LaTeX math formatting (`$$`, `\frac`, `\mathbf`, `\mathbb`, `$x$`, etc.). Use plain Unicode and Markdown.
- Never wrap Markdown tables inside triple-backtick code blocks. Use standard Markdown tables (`| Col | Col |`).
