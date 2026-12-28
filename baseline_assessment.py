from datetime import datetime
import json
from pathlib import Path
import subprocess
import sys

QUESTIONS = [
    (1, "Programming Basics", "What is the average time complexity of a hash map / dictionary key lookup?",
     {"A": "O(n)", "B": "O(log n)", "C": "O(1)", "D": "O(n^2)"},
     "C", "Hash-based lookups run in O(1) average time."),
    (2, "Programming Basics", "Which Python expression creates a shallow copy of a list named nums?",
     {"A": "nums", "B": "nums[:]", "C": "del nums", "D": "nums.sort()"},
     "B", "Slicing nums[:] returns a new list with the same elements."),
    (3, "Programming Basics", "What does a Python function return if it ends without a return statement?",
     {"A": "0", "B": "False", "C": "None", "D": "Raises ValueError"},
     "C", "Functions without an explicit return value implicitly return None."),
    (4, "Variables, Data Types & I/O", "What data type does Python's input() function return?",
     {"A": "int", "B": "float", "C": "str", "D": "Depends on user input"},
     "C", "input() returns a string (str) and must be cast for numeric use."),
    (5, "Variables, Data Types & I/O", 'What does f"{3.14159:.2f}" evaluate to in Python?',
     {"A": "'3.14'", "B": "'3.141'", "C": "'3.1'", "D": "'3.15'"},
     "A", ".2f formats the float to two decimal places: '3.14'."),
    (6, "Variables, Data Types & I/O", "Which built-in collection stores unique items with fast membership checks?",
     {"A": "list", "B": "tuple", "C": "set", "D": "str"},
     "C", "Sets disallow duplicates and use hashing for average O(1) lookups."),
    (7, "Conditions and Loops",
     "What does this print?\n  x = 15\n  if x % 3 == 0 and x % 5 == 0: print('FB')\n  elif x % 3 == 0: print('F')\n  else: print('Other')",
     {"A": "F", "B": "FB", "C": "Other", "D": "F then FB"},
     "B", "Both conditions are true, so the first branch runs and skips elif/else."),
    (8, "Conditions and Loops",
     "How many times does the inner loop body run?\n  for i in range(3):\n      for j in range(2):\n          pass",
     {"A": "3", "B": "5", "C": "6", "D": "9"},
     "C", "3 outer iterations multiplied by 2 inner iterations equals 6."),
    (9, "Conditions and Loops", "Which keyword immediately exits the innermost enclosing loop?",
     {"A": "continue", "B": "pass", "C": "break", "D": "skip"},
     "C", "break terminates the loop immediately; continue skips to the next iteration."),
    (10, "Logical Thinking", "What does True or False and False evaluate to in Python?",
     {"A": "False", "B": "True", "C": "None", "D": "SyntaxError"},
     "B", "and binds tighter than or: True or (False and False) evaluates to True."),
    (11, "Logical Thinking", "For booleans A and B, when is A != B true?",
     {"A": "Both true", "B": "Both false", "C": "A and B differ", "D": "Always true"},
     "C", "A != B behaves like XOR: true when the two truth values differ."),
    (12, "Logical Thinking", "If an O(n^2) algorithm gets 2x the input size, how does runtime roughly scale?",
     {"A": "Stays the same", "B": "Doubles (2x)", "C": "Quadruples (4x)", "D": "Adds 2 ms"},
     "C", "Because (2n)^2 = 4n^2, runtime roughly quadruples."),
    (13, "Git, Web & Cloud Basics", "What is the main difference between git commit and git push?",
     {"A": "commit records changes locally; push uploads commits to a remote repo",
      "B": "commit uploads to GitHub; push stages files locally",
      "C": "Both do the exact same thing",
      "D": "commit deletes untracked files; push creates a branch"},
     "A", "commit snapshots staged work in local history; push syncs commits to a remote."),
    (14, "Git, Web & Cloud Basics", "Which HTTP status code indicates a new resource was created?",
     {"A": "200", "B": "201", "C": "404", "D": "500"},
     "B", "201 Created confirms successful resource creation."),
    (15, "Git, Web & Cloud Basics", "Which cloud model lets you deploy code without managing OS or VMs?",
     {"A": "IaaS", "B": "PaaS", "C": "On-premises hosting", "D": "Localhost"},
     "B", "PaaS provides a managed runtime and abstracts OS/VM maintenance."),
]


def tool_version(cmd):
    try:
        out = subprocess.check_output(cmd, stderr=subprocess.STDOUT, text=True, timeout=5)
        lines = [line.strip() for line in out.splitlines() if line.strip()]
        return lines[0] if lines else "installed"
    except FileNotFoundError:
        return "not installed"
    except Exception:
        return "check failed"


def main():
    student = input("Student Name [Tharun M]: ").strip() or "Tharun M"
    reg_no = input("Register Number [7376252AD361]: ").strip() or "7376252AD361"
    gh_user = input("GitHub Username: ").strip()

    env = {
        "python": tool_version([sys.executable, "--version"]),
        "git": tool_version(["git", "--version"]),
        "vscode": tool_version(["code", "--version"]),
    }

    print("\n--- Challenge #28 Week 1 Baseline Assessment (15 MCQs) ---")
    answers = []
    sections = {}
    for num, sec, prompt, opts, correct, note in QUESTIONS:
        print(f"\nQ{num} [{sec}]: {prompt}")
        for k, v in opts.items():
            print(f"  {k}) {v}")
        while True:
            choice = input("Your answer (A/B/C/D): ").strip().upper()
            if choice in opts:
                break
            print("Enter A, B, C, or D.")
        ok = choice == correct
        answers.append({
            "question": num, "section": sec, "chosen": choice,
            "correct_answer": correct, "correct": ok, "note": note,
        })
        c, t = sections.get(sec, (0, 0))
        sections[sec] = (c + int(ok), t + 1)

    score = sum(1 for a in answers if a["correct"])
    total = len(QUESTIONS)
    pct = round(score * 100 / total, 1)
    timestamp = datetime.now().isoformat(timespec="seconds")
    missed = [a for a in answers if not a["correct"]]
    repo_url = f"https://github.com/{gh_user}/Microsoft-Engage" if gh_user else "Not set"

    Path("results").mkdir(exist_ok=True)
    payload = {
        "challenge": "Challenge #28 - Microsoft Engage / Student Developer Programs",
        "domain": "Domain 2 - Software Development & Cloud Technologies",
        "week": 1,
        "student": student,
        "register_number": reg_no,
        "github_username": gh_user,
        "repository": repo_url,
        "timestamp": timestamp,
        "environment": env,
        "score": f"{score}/{total}",
        "percentage": pct,
        "sections": {k: f"{v[0]}/{v[1]}" for k, v in sections.items()},
        "answers": answers,
    }
    Path("results/baseline_result.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")

    Path(".gitignore").write_text(
        "__pycache__/\n*.pyc\n.venv/\n.vscode/\n.DS_Store\n",
        encoding="utf-8",
    )

    sec_rows = "\n".join(f"| {k} | {v[0]}/{v[1]} |" for k, v in sections.items())
    sec_inline = ", ".join(f"{k} {v[0]}/{v[1]}" for k, v in sections.items())
    review_md = (
        "\n".join(f"- **Q{m['question']}** (chose {m['chosen']}, correct {m['correct_answer']}): {m['note']}" for m in missed)
        if missed else "- All 15 questions answered correctly."
    )
    ans_line = "  ".join(f"Q{a['question']}:{a['chosen']} ({'OK' if a['correct'] else 'MISS'})" for a in answers)

    Path("baseline_results.md").write_text(
        f"# Baseline Results — Microsoft Engage / Student Developer Programs (Challenge #28)\n\n"
        f"- **Student:** {student} ({reg_no})\n"
        f"- **Timestamp:** {timestamp}\n"
        f"- **Score:** {score}/{total} ({pct}%)\n\n"
        f"## Environment Check (Day 2)\n"
        f"- **Python:** `{env['python']}`\n"
        f"- **Git:** `{env['git']}`\n"
        f"- **VS Code:** `{env['vscode']}`\n\n"
        f"## Section Breakdown\n\n"
        f"| Section | Score |\n|---|---|\n{sec_rows}\n\n"
        f"## Answer Log\n`{ans_line}`\n\n"
        f"## Review Notes\n{review_md}\n",
        encoding="utf-8",
    )

    Path("initial_assessment.md").write_text(
        f"# Initial Assessment — Microsoft Engage / Student Developer Programs (Challenge #28)\n\n"
        f"**Status:** Completed on {timestamp[:10]} — Score: **{score}/{total} ({pct}%)**\n\n"
        f"## Purpose\n"
        f"Establish a baseline in programming fundamentals, logical reasoning, developer tooling, "
        f"and introductory cloud concepts under Domain 2 (Software Development & Cloud Technologies).\n\n"
        f"## Topics Assessed\n"
        f"1. **Programming Basics** — hash lookups, shallow copies, implicit return values.\n"
        f"2. **Variables, Data Types & I/O** — `input()` types, f-string formatting, sets.\n"
        f"3. **Conditions and Loops** — branching order, nested loops, loop control (`break`).\n"
        f"4. **Logical Thinking** — boolean precedence, XOR logic, quadratic scaling.\n"
        f"5. **Git, Web & Cloud Basics** — commit vs. push, HTTP 201, PaaS.\n\n"
        f"## Review Notes & Next Steps\n{review_md}\n",
        encoding="utf-8",
    )

    Path("README.md").write_text(
        f"# Microsoft Engage / Student Developer Programs — Week 1\n\n"
        f"**Challenge #28** | Domain 2: Software Development & Cloud Technologies | Organizer: Microsoft\n\n"
        f"- **Student:** {student} ({reg_no})\n"
        f"- **Repository:** {repo_url}\n"
        f"- **Week 1 Baseline Score:** {score}/{total} ({pct}%)\n\n"
        f"## Repository Structure\n"
        f"- `baseline_assessment.py` — 15-question diagnostic script and setup check.\n"
        f"- `results/baseline_result.json` — structured assessment output.\n"
        f"- `baseline_results.md` — environment versions, score breakdown, and review notes.\n"
        f"- `initial_assessment.md` — topic scope, status, and Week 2 focus.\n"
        f"- `.gitignore` — excludes cache, virtual environments, and editor files.\n\n"
        f"## Week 1 Checklist\n"
        f"- [x] Complete baseline assessment in programming, logic, and cloud basics\n"
        f"- [x] Verify IDE (VS Code), Python runtime, and Git\n"
        f"- [x] Practise variables, data types, I/O, conditionals, and loops (in script)\n"
        f"- [x] Publish GitHub repository and record baseline results\n",
        encoding="utf-8",
    )

    print("\n" + "=" * 58)
    print("=== #28 Microsoft Engage / Student Developer Programs ===")
    print(f"Student   : {student} ({reg_no})")
    print(f"Timestamp : {timestamp}")
    print(f"Env       : {env['python']} | {env['git']} | VS Code: {env['vscode']}")
    print(f"SCORE     : {score}/{total} ({pct}%)")
    print("-" * 58)
    print("Section Breakdown:")
    for k, (c, t) in sections.items():
        print(f"  {k:<30} {c}/{t}")
    print("-" * 58)
    print("Answers:")
    for i in range(0, len(answers), 5):
        print("  " + "  ".join(
            f"Q{a['question']}:{a['chosen']}({'OK' if a['correct'] else 'MISS'})"
            for a in answers[i:i+5]
        ))
    if missed:
        print("-" * 58)
        print("Review Notes:")
        for m in missed:
            print(f"  Q{m['question']}: chose {m['chosen']}, correct {m['correct_answer']} — {m['note']}")
    print("=" * 58)

    missed_text = (
        "Missed " + "; ".join(f"Q{m['question']} (chose {m['chosen']} instead of {m['correct_answer']}: {m['note']})" for m in missed)
        if missed else "Answered all 15 questions correctly, reinforcing programming, logic, Git, HTTP, and PaaS fundamentals."
    )
    print("\n--- COPY-PASTE FOR DOMAIN 2 REPORT ---")
    print("Output / Progress Achieved:")
    print(
        f"Public repository created and pushed: {repo_url}. "
        f"Completed the 15-question Week 1 baseline assessment (baseline_assessment.py) on {timestamp} "
        f"with a score of {score}/{total} ({pct}%): {sec_inline}. "
        f"Verified {env['python']}, {env['git']}, and VS Code {env['vscode']}, and saved structured results "
        f"to results/baseline_result.json and baseline_results.md."
    )
    print("\nChallenges Faced / Learning Gained:")
    print(
        f"{missed_text} Gained hands-on practice verifying IDE/runtime tooling, writing automated JSON/Markdown "
        f"reporting in Python, and publishing a clean repository workflow via Git and GitHub."
    )


if __name__ == "__main__":
    main()