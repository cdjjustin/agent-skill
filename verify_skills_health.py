import os
import json
import sys

SKILLS_DIR = os.path.dirname(os.path.abspath(__file__))
TARGET_SKILLS = [
    "code-review-cskill",
    "unit-test-cskill",
    "style-consistency-cskill",
    "chinese-interaction-cskill",
    "code-integrity-cskill"
]

def check_skill(skill_name):
    print(f"\nChecking {skill_name}...")
    skill_path = os.path.join(SKILLS_DIR, skill_name)
    
    # 1. Check Directory
    if not os.path.isdir(skill_path):
        print(f"❌ Directory not found: {skill_path}")
        return False
        
    # 2. Check marketplace.json
    mp_path = os.path.join(skill_path, ".claude-plugin", "marketplace.json")
    if not os.path.isfile(mp_path):
        print(f"❌ marketplace.json not found at {mp_path}")
        return False
        
    try:
        with open(mp_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            if data.get('name') != skill_name:
                 print(f"⚠️ Warning: Name mismatch in marketplace.json. Expected {skill_name}, got {data.get('name')}")
            print("✅ marketplace.json is valid.")
    except Exception as e:
        print(f"❌ marketplace.json invalid: {e}")
        return False

    # 3. Check SKILL.md
    skill_md_path = os.path.join(skill_path, "SKILL.md")
    if not os.path.isfile(skill_md_path):
        print(f"❌ SKILL.md not found at {skill_md_path}")
        return False
    
    with open(skill_md_path, 'r', encoding='utf-8') as f:
        content = f.read()
        if not content.startswith("---"):
            print("⚠️ Warning: SKILL.md might missing frontmatter")
        else:
            print("✅ SKILL.md has present.")

    # 4. Check scripts
    scripts_path = os.path.join(skill_path, "scripts")
    if os.path.isdir(scripts_path):
        scripts = [f for f in os.listdir(scripts_path) if f.endswith(".py")]
        print(f"✅ Found {len(scripts)} python scripts in scripts/")
        # Compile check
        for s in scripts:
            try:
                with open(os.path.join(scripts_path, s), 'r', encoding='utf-8') as f:
                    compile(f.read(), s, 'exec')
            except Exception as e:
                print(f"❌ Script syntax error in {s}: {e}")
                return False
    else:
        print("⚠️ Warning: scripts/ directory missing (might be OK if skill has no scripts)")

    print(f"🎉 {skill_name} is READY!")
    return True

def main():
    all_pass = True
    for skill in TARGET_SKILLS:
        if not check_skill(skill):
            all_pass = False
            
    if all_pass:
        print("\n\n✨ All global skills passed health checks.")
    else:
        print("\n\n❌ Some skills failed checks.")
        sys.exit(1)

if __name__ == "__main__":
    main()
