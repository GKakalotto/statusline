# statusline

统一管理 **Claude Code** 与 **Code Buddy** 的自定义状态栏脚本。

每个子目录是一个独立的状态栏实现：从 stdin 读取工具注入的 JSON，输出一行状态信息（模型 / 上下文用量 / 代理 / Git 分支 / 花费等），仅依赖 Python 标准库，无第三方依赖。

## 目录结构

```
statusline/
├── install.py          # 顶层安装器：按顺序询问并运行各子安装器
├── claude/             # Claude Code 状态栏
│   ├── statusline.py   # 状态栏脚本（从 stdin 读取 JSON）
│   ├── install.py      # 安装：复制到 ~/.claude 并写入 settings.json
│   └── README.md       # 字段说明与配置示例
└── codebuddy/          # Code Buddy 状态栏
    ├── statusline.py
    ├── install.py      # 安装：复制到 ~/.codebuddy 并写入 settings.json
    └── README.md
```

## 安装

### 一键安装（推荐）

在仓库根目录运行：

```bash
python3 install.py
```

脚本会依次询问是否安装 Claude Code、Code Buddy 的状态栏，按需确认即可。

### 单独安装

进入对应子目录直接运行其安装脚本：

```bash
python3 claude/install.py      # 仅安装 Claude Code 状态栏
python3 codebuddy/install.py   # 仅安装 Code Buddy 状态栏
```

### 手动安装

把 `statusline.py` 放到目标配置目录（如 `~/.claude/` 或 `~/.codebuddy/`），并在对应 `settings.json` 中配置 `statusLine`：

```json
{
  "statusLine": {
    "type": "command",
    "command": "python3 /path/to/statusline/statusline.py",
    "padding": 0,
    "refreshInterval": 1
  }
}
```

> Claude Code 还需 `"verbose": true` 才能输出思考状态与花费信息。详见各子目录的 `README.md`。

## 效果示例

Claude Code：

```plain
[glm-5.2·high·💭] │ ●●●○○○○○○○ 37% 63.00k/200.00k │ ⚡ researcher │ main │ 💰 $0.00
```

Code Buddy：

```plain
[Hy3] │ ●○○○○○○○○○ 14% 27.32k/192.00k │ main
```

进度条颜色随上下文用量变化：🟢 < 50%、🟡 50%~80%、🔴 > 80%。

## 子项目

- [Claude Code 状态栏](claude/README.md)
- [Code Buddy 状态栏](codebuddy/README.md)

## License

[MIT](LICENSE) © Kakalotto
