import os
import sys

# Define the SKILL.md content
SKILL_CONTENT = """---
name: prime-directive
description: Enforce the Prime Directive (最高原則), requiring ELI5 (小朋友解說) summaries, why-not-what code comments, technical updates, and immediate push-to-branch workflows.
---

# Prime Directive & ELI5 Explanations (最高原則與小朋友解說)

Whenever you (the AI agent) perform any code modifications, refactorings, or updates, you MUST strictly adhere to the Prime Directive.

## The Prime Directive (最高原則)

1. **嬰兒級/小朋友解說 (ELI5 / Explain Like I'm 5)**:
   - Provide a simplified, non-technical explanation of the changes in the chat response. It should be understandable by a non-developer (e.g., a family member or caregiver).
   - In traditional Chinese: 「小朋友解說」。

2. **程式碼註解 (Code Comments - Why, Not What)**:
   - Comment the code to explain the reasoning, context, and decisions. Explain "why", not just "what".
   - Highlight any potential traps, non-intuitive solutions, or execution order requirements.
   - Traditional Chinese comments are preferred (concise and without prefix '繁體中文註解：').

3. **技術文件 (TECHNICAL.md)**:
   - Update `TECHNICAL.md` for any architecture-level or feature-level changes to detail decisions and rejected alternatives.

4. **Commit & Push (Git Workflow)**:
   - Always work on a new branch (do not commit directly to `main` unless it's trivial and allowed).
   - Commit and push immediately after completing each task.
   - Commit message format:
     ```text
     type: Subject Line

     Detailed explanation of why this change was made.
     ```
"""

# Define the AGENTS.md rules content to append/write
RULES_CONTENT = """# Prime Directive (最高原則)

每次修改，不論大小，都必須做以下四件事：

1. **小朋友解說** — 在回應裡用最簡單的語言說明這個改動做了什麼，讓完全不懂技術的人也看得懂。
2. **程式碼註解** — 在修改的程式碼裡加上註解，說明「為什麼這樣做」（why, not what）。特別標記：有坑的地方、非直覺的決策、重要的執行順序。
3. **技術文件** — 涉及架構或新功能時更新 `TECHNICAL.md`，說明設計決策與排除的替代方案。
4. **Commit & Push** — 所有修正都必須開新的 branch。每做好一件事立刻 commit 且 push，不累積。Message 格式：`type: 標題\\n\\n詳細 why`。
"""

def install_globally():
    print("Installing global skill...")
    global_skill_dir = "/Users/pac/.gemini/config/skills/prime-directive"
    os.makedirs(global_skill_dir, exist_ok=True)
    
    with open(os.path.join(global_skill_dir, "SKILL.md"), "w", encoding="utf-8") as f:
        f.write(SKILL_CONTENT)
    print(f"Global skill installed at: {global_skill_dir}/SKILL.md")
    
    global_rules_path = "/Users/pac/.gemini/config/AGENTS.md"
    if os.path.exists(global_rules_path):
        with open(global_rules_path, "r", encoding="utf-8") as f:
            content = f.read()
        if "最高原則" not in content:
            with open(global_rules_path, "a", encoding="utf-8") as f:
                f.write("\n\n" + RULES_CONTENT)
            print(f"Appended Prime Directive rules to global AGENTS.md at {global_rules_path}")
    else:
        with open(global_rules_path, "w", encoding="utf-8") as f:
            f.write(RULES_CONTENT)
        print(f"Created global AGENTS.md with Prime Directive rules at {global_rules_path}")

def find_git_repos(base_dir):
    repos = []
    for root, dirs, files in os.walk(base_dir):
        if ".git" in dirs:
            repos.append(root)
            # Don't descend into git repo subdirectories
            dirs.remove(".git")
    return repos

def install_in_repos():
    # Dynamically find the interview directory relative to this script
    # This script is at /Users/pac/codes/interview/workspace/scripts/install_prime_directive.py
    script_dir = os.path.dirname(os.path.abspath(__file__))
    interview_dir = os.path.dirname(os.path.dirname(script_dir))
    
    print(f"Searching for Git repositories in: {interview_dir}")
    repos = find_git_repos(interview_dir)
    print(f"Found {len(repos)} repositories.")
    
    for repo in repos:
        print(f"Installing in repo: {repo}")
        
        # 1. Install local skill
        local_skill_dir = os.path.join(repo, ".agents", "skills", "prime-directive")
        os.makedirs(local_skill_dir, exist_ok=True)
        with open(os.path.join(local_skill_dir, "SKILL.md"), "w", encoding="utf-8") as f:
            f.write(SKILL_CONTENT)
            
        # 2. Append/Write to repo-level AGENTS.md / GEMINI.md
        paths_to_check = [
            os.path.join(repo, "AGENTS.md"),
            os.path.join(repo, "GEMINI.md"),
            os.path.join(repo, "CLAUDE.md"),
            os.path.join(repo, ".agents", "AGENTS.md")
        ]
        
        updated_any = False
        for p in paths_to_check:
            if os.path.exists(p):
                with open(p, "r", encoding="utf-8") as f:
                    content = f.read()
                if "最高原則" not in content and "Prime Directive" not in content:
                    with open(p, "a", encoding="utf-8") as f:
                        f.write("\n\n" + RULES_CONTENT)
                    print(f"  -> Appended rules to existing: {p}")
                    updated_any = True
                else:
                    print(f"  -> Rules already exist in: {p}")
                    updated_any = True
                    
        if not updated_any:
            # Create .agents/AGENTS.md
            agents_dir = os.path.join(repo, ".agents")
            os.makedirs(agents_dir, exist_ok=True)
            agents_file = os.path.join(agents_dir, "AGENTS.md")
            with open(agents_file, "w", encoding="utf-8") as f:
                f.write(RULES_CONTENT)
            print(f"  -> Created local rule file: {agents_file}")

if __name__ == "__main__":
    install_globally()
    install_in_repos()
    print("Done!")
