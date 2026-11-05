# Status Line

统一管理 **Claude Code** 与 **Code Buddy** 的自定义状态栏脚本。

每个子目录是一个独立实现：从 stdin 读取工具注入的 JSON，输出一行状态信息，仅依赖 Python 标准库。



## 效果示例

[Claude Code](claude/README.md)：

```plain
[glm-5.2·high·💭] │ ●●●○○○○○○○ 37% 63.00k/200.00k │ ⚡ researcher │ main │ 💰 $0.00
```

[Code Buddy](codebuddy/README.md)：

```plain
[Hy3] │ ●○○○○○○○○○ 14% 27.32k/192.00k │ main
```

进度条颜色随上下文用量变化：

- 🟢 < 50%
- 🟡 50% ~ 80%
- 🔴 > 80%



## 安装

**一键安装**

```bash
python3 install.py                 # 一键安装，按需确认是否安装各子项
```



**单独安装**

~~~bash
python3 claude/install.py          # 仅安装 Claude Code
python3 codebuddy/install.py       # 仅安装 Code Buddy
~~~

