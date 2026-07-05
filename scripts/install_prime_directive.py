import os
import sys
import shutil

# 繁體中文註解：解析當前腳本所在的目錄，藉此定位整個 workspace 以及父層的 interview 資料夾
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACE_DIR = os.path.dirname(SCRIPT_DIR)
INTERVIEW_DIR = os.path.dirname(WORKSPACE_DIR)

# 繁體中文註解：設定模板來源目錄，方便後續讀取與派送
TEMPLATES_RULES_DIR = os.path.join(WORKSPACE_DIR, "templates", "rules")
TEMPLATES_SKILLS_DIR = os.path.join(WORKSPACE_DIR, "templates", "skills")

# 繁體中文註解：載入所有 AI 規則與轉接器的範本內容
def load_templates():
    templates = {}
    
    # 規則檔案清單
    rule_files = {
        "AGENTS.md": "AGENTS.md",
        "CLAUDE.md": "CLAUDE.md",
        "GEMINI.md": "GEMINI.md",
        "project.mdc": "project.mdc",
        "copilot-instructions.md": "copilot-instructions.md",
        "devin-knowledge.md": "devin-knowledge.md"
    }
    
    for key, filename in rule_files.items():
        path = os.path.join(TEMPLATES_RULES_DIR, filename)
        try:
            with open(path, "r", encoding="utf-8") as f:
                templates[key] = f.read()
        except FileNotFoundError:
            print(f"Warning: Template file {filename} not found at {path}")
            templates[key] = ""
            
    return templates

TEMPLATES = load_templates()

# 繁體中文註解：定義要複製的自訂技能清單，供後續在全域及各專案中部署
SKILLS_LIST = ["prime-directive", "eli5-teacher", "repo-onboarding", "frontend-review"]

def install_globally():
    print("Installing global rules and skills...")
    
    # 繁體中文註解：定義 Antigravity 與 Codex CLI 的全域路徑，以利全域載入技能
    global_paths = {
        "gemini": {
            "skills_dir": "/Users/pac/.gemini/config/skills",
            "agents_file": "/Users/pac/.gemini/config/AGENTS.md"
        },
        "codex": {
            "skills_dir": "/Users/pac/.codex/skills",
            "agents_file": "/Users/pac/.codex/AGENTS.md"
        }
    }
    
    for agent, paths in global_paths.items():
        # 1. 部署全域憲法
        agents_file = paths["agents_file"]
        os.makedirs(os.path.dirname(agents_file), exist_ok=True)
        with open(agents_file, "w", encoding="utf-8") as f:
            f.write(TEMPLATES.get("AGENTS.md", ""))
        print(f"Global AGENTS.md for {agent} installed at: {agents_file}")
        
        # 2. 部署全域技能
        skills_dir = paths["skills_dir"]
        for skill in SKILLS_LIST:
            skill_src_path = os.path.join(TEMPLATES_SKILLS_DIR, skill, "SKILL.md")
            if os.path.exists(skill_src_path):
                skill_dest_dir = os.path.join(skills_dir, skill)
                os.makedirs(skill_dest_dir, exist_ok=True)
                shutil.copy2(skill_src_path, os.path.join(skill_dest_dir, "SKILL.md"))
                print(f"  -> Global skill '{skill}' deployed to {skill_dest_dir}")

def find_git_repos(base_dir):
    repos = []
    # 繁體中文註解：使用 os.walk 遞迴搜尋所有的 Git 專案，以執行批次安裝
    for root, dirs, files in os.walk(base_dir):
        if ".git" in dirs:
            repos.append(root)
            dirs.remove(".git")  # 繁體中文註解：避免進入 .git 內部，節省掃描時間
    return repos

def deploy_to_repo(repo):
    print(f"Deploying rules and adapters to: {repo}")
    
    # 1. 部署核心憲法 (強制覆寫，杜絕舊有混亂規則)
    agents_path = os.path.join(repo, "AGENTS.md")
    with open(agents_path, "w", encoding="utf-8") as f:
        f.write(TEMPLATES.get("AGENTS.md", ""))
    print(f"  -> Deployed core constitution: {agents_path}")
    
    # 繁體中文註解：清理舊的 .agents/AGENTS.md 避免讀到舊憲法，寫入指向根目錄的薄轉接提示
    old_agents_agents = os.path.join(repo, ".agents", "AGENTS.md")
    if os.path.exists(old_agents_agents) or os.path.exists(os.path.join(repo, ".agents")):
        os.makedirs(os.path.join(repo, ".agents"), exist_ok=True)
        with open(old_agents_agents, "w", encoding="utf-8") as f:
            f.write("# Rule Redirect\nRefer to AGENTS.md at the project root.\n")
            
    # 2. 部署 Claude Code 轉接器
    claude_path = os.path.join(repo, "CLAUDE.md")
    with open(claude_path, "w", encoding="utf-8") as f:
        f.write(TEMPLATES.get("CLAUDE.md", ""))
        
    # 3. 部署 Gemini 轉接器
    gemini_path = os.path.join(repo, "GEMINI.md")
    with open(gemini_path, "w", encoding="utf-8") as f:
        f.write(TEMPLATES.get("GEMINI.md", ""))
        
    # 4. 部署 Cursor 轉接器
    cursor_dir = os.path.join(repo, ".cursor", "rules")
    os.makedirs(cursor_dir, exist_ok=True)
    with open(os.path.join(cursor_dir, "project.mdc"), "w", encoding="utf-8") as f:
        f.write(TEMPLATES.get("project.mdc", ""))
        
    # 5. 部署 Copilot 轉接器
    copilot_dir = os.path.join(repo, ".github")
    os.makedirs(copilot_dir, exist_ok=True)
    with open(os.path.join(copilot_dir, "copilot-instructions.md"), "w", encoding="utf-8") as f:
        f.write(TEMPLATES.get("copilot-instructions.md", ""))
        
    # 6. 部署 Devin 可攜式知識庫
    devin_dir = os.path.join(repo, "docs", "ai")
    os.makedirs(devin_dir, exist_ok=True)
    with open(os.path.join(devin_dir, "devin-knowledge.md"), "w", encoding="utf-8") as f:
        f.write(TEMPLATES.get("devin-knowledge.md", ""))
        
    # 7. 部署 Skills 至三處 (專案 root/skills, .agents/skills, .codex/skills)
    skill_dest_bases = [
        os.path.join(repo, "skills"),
        os.path.join(repo, ".agents", "skills"),
        os.path.join(repo, ".codex", "skills")
    ]
    
    for base in skill_dest_bases:
        for skill in SKILLS_LIST:
            skill_src_path = os.path.join(TEMPLATES_SKILLS_DIR, skill, "SKILL.md")
            if os.path.exists(skill_src_path):
                dest_dir = os.path.join(base, skill)
                os.makedirs(dest_dir, exist_ok=True)
                shutil.copy2(skill_src_path, os.path.join(dest_dir, "SKILL.md"))
                
    print(f"  -> Completed adapters and skills deployment for {repo}")

def install_in_repos():
    print(f"Searching for Git repositories in: {INTERVIEW_DIR}")
    repos = find_git_repos(INTERVIEW_DIR)
    print(f"Found {len(repos)} repositories.")
    
    for repo in repos:
        deploy_to_repo(repo)

if __name__ == "__main__":
    install_globally()
    install_in_repos()
    print("All installations completed successfully!")
