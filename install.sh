#!/bin/bash

# 定义安装目录 (XDG Data Home)
INSTALL_DIR="$HOME/.local/share/aca"

echo "Installing ACA to $INSTALL_DIR ..."

# 1. 创建目录
mkdir -p "$INSTALL_DIR"

# 2. 复制源码
cp src/aca_core.py "$INSTALL_DIR/"
cp src/aca_wrapper.sh "$INSTALL_DIR/"

# 3. 提示用户配置
SHELL_CONFIG=""
if [[ "$SHELL" == */zsh ]]; then
    SHELL_CONFIG="$HOME/.zshrc"
elif [[ "$SHELL" == */bash ]]; then
    SHELL_CONFIG="$HOME/.bashrc"
fi

echo ""
echo "✅ Installation complete! Run the following commands to finish setup:"
echo ""
echo "echo 'source $INSTALL_DIR/aca_wrapper.sh' >> $SHELL_CONFIG"
echo "source $SHELL_CONFIG"
echo ""