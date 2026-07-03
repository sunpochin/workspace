import os
import sys
import shutil

# Resolve workspace directories
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACE_DIR = os.path.dirname(SCRIPT_DIR)
INTERVIEW_DIR = os.path.dirname(WORKSPACE_DIR)

# Resolve template paths
SKILL_TEMPLATE = os.path.join(WORKSPACE_DIR, "templates", "skills", "prime-directive", "SKILL.md")
RULES_TEMPLATE = os.path.join(WORKSPACE_DIR, "templates", "rules", "AGENTS.md")

# Load template contents
try:
    with open(SKILL_TEMPLATE, "r", encoding="utf-8") as f:
        SKILL_CONTENT = f.read()
except FileNotFoundError:
    print(f"Error: Skill template not found at {SKILL_TEMPLATE}")
    sys.exit(1)

try:
    with open(RULES_TEMPLATE, "r", encoding="utf-8") as f:
        RULES_CONTENT = f.read()
except FileNotFoundError:
    print(f"Error: Rules template not found at {RULES_TEMPLATE}")
    sys.exit(1)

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
    print(f"Searching for Git repositories in: {INTERVIEW_DIR}")
    repos = find_git_repos(INTERVIEW_DIR)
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
