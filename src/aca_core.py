#!/usr/bin/env python3
import os
import sys
import json
import argparse
from pathlib import Path

# --- XDG 配置 ---
# 配置文件路径: ~/.config/aca/mapping.json
CONFIG_DIR = Path.home() / ".config" / "aca"
DB_FILE = CONFIG_DIR / "mapping.json"

def load_db():
    if not DB_FILE.exists():
        return {}
    try:
        with open(DB_FILE, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_db(db):
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    with open(DB_FILE, 'w') as f:
        json.dump(db, f, indent=2)

def main():
    parser = argparse.ArgumentParser(description="Auto Conda Activate Core Logic")
    parser.add_argument('--set', help='Set environment for current dir')
    parser.add_argument('--auto', action='store_true', help='Auto activate based on cwd')
    parser.add_argument('--list', action='store_true', help='List all mappings')
    args = parser.parse_args()

    db = load_db()
    cwd = str(Path.cwd())

    # 1. 绑定环境: aca --set <env_name>
    if args.set:
        env_name = args.set
        db[cwd] = env_name
        save_db(db)
        # 输出 Shell 命令：打印提示信息
        print(f"echo '\033[32m[ACA]\033[0m Linked directory to Conda env: \033[36m{env_name}\033[0m'")
        # 立即激活一次
        print(f"conda activate {env_name}")

    # 2. 列出所有配置: aca --list
    elif args.list:
        # 这里直接打印到 stderr，避免被 eval 解析出错，或者封装在 echo 里
        print("echo 'Current ACA Mappings:'")
        for path, env in db.items():
            print(f"echo '  {path} -> {env}'")

    # 3. 自动激活: aca (无参数)
    else:
        # 优先查找精确匹配
        env_name = db.get(cwd)
        
        # 如果没找到，可以在这里加逻辑去递归查找父目录 (可选)
        
        if env_name:
            # 检查当前是否已经是这个环境，避免重复激活 (可选优化)
            current_env = os.environ.get('CONDA_DEFAULT_ENV')
            if current_env != env_name:
                print(f"conda activate {env_name}")
                # 可选：显示静默提示
                # print(f"echo '[ACA] Auto-activated: {env_name}'")
        else:
            # 什么都不做，或者打印调试信息到 stderr
            pass

if __name__ == "__main__":
    main()