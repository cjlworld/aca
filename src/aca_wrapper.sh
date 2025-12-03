
# ACA - Auto Conda Activate
# This file should be sourced in .zshrc or .bashrc

function aca() {
    # 1. 动态获取当前脚本所在的目录 (~/.local/share/aca)
    local SCRIPT_DIR
    if [ -n "$ZSH_VERSION" ]; then
       # Zsh 获取 source 文件路径的方法
       SCRIPT_DIR=$(dirname "${(%):-%x}")
    else
       # Bash 获取 source 文件路径的方法
       SCRIPT_DIR=$(dirname "${BASH_SOURCE[0]}")
    fi

    local PY_SCRIPT="$SCRIPT_DIR/aca_core.py"

    # 2. 检查 Python 脚本是否存在
    if [[ ! -f "$PY_SCRIPT" ]]; then
        echo "[ACA Error] Core script not found at $PY_SCRIPT"
        return 1
    fi

    # 3. 执行逻辑
    if [[ "$1" == "--set" || "$1" == "--list" ]]; then
        # 显式标志模式，传递参数并 eval 结果
        eval "$(python3 "$PY_SCRIPT" "$@")"
    elif [[ -n "$1" ]]; then
        # 有参数但不是标志：自动转换为 --set 模式
        eval "$(python3 "$PY_SCRIPT" --set "$1")"
    else
        # 无参数：默认模式 (Auto activate)
        eval "$(python3 "$PY_SCRIPT" --auto)"
    fi
}