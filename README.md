# ACA - Auto Conda Activate

自动管理 Conda 环境的轻量工具。为目录绑定 Conda 环境，进入时自动激活。

## Usage

**绑定环境并激活**
```bash
cd ~/my-project
aca myenv          # 绑定当前目录到 myenv 环境并激活
```

**自动激活**
```bash
cd ~/my-project    # 进入已绑定的目录
aca                # 自动激活对应环境
```

**查看配置**
```bash
aca --list         # 列出所有目录-环境映射
```

## Installation

```bash
git clone https://github.com/cjlworld/aca.git
cd aca
bash install.sh
```

然后将以下内容添加到 `~/.bashrc` 或 `~/.zshrc`：

```bash
source ~/.local/share/aca/aca_wrapper.sh
```

重新加载配置：
```bash
source ~/.bashrc    # 或 source ~/.zshrc
```