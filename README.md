# stopwatch

> 零依赖的正计时秒表:单行刷新、Ctrl+C 结束并入账、标签统计。
> 与 [pomo](https://github.com/JAKE1266/pomo)(番茄钟倒计时)是一对。

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen)
![Tests](https://img.shields.io/badge/tests-12%20passing-success)

## ✨ 特性

- ⏱ **正计时**:单行刷新 `[标签] HH:MM:SS`(小时数不封顶)
- 🛡 **中断入账**:Ctrl+C 按实际时长记录,急事走人也不留空白
- 🏷 **标签统计**:今日与累计的次数 / 总时长,按标签汇总
- 💾 **本地存储**:JSON 原子写入;`--store` 随意分库
- 🔕 **零打扰**:无网络、无后台进程
- 🧪 **12 个单元测试**;GitHub Actions 三系统 × 三 Python 版本 CI

## 📦 安装

```bash
git clone https://github.com/JAKE1266/stopwatch.git
cd stopwatch
python -m stopwatch --help    # 克隆即用

pip install .                 # 或安装为命令(获得 stopwatch 命令)
```

## 🚀 快速上手

```bash
stopwatch start --label 写代码       # 开始计时,Ctrl+C 结束并入账
stopwatch stats                     # 今日与累计统计
stopwatch start --instant --seconds 600 --label 会议   # 补录 10 分钟
```

### 效果预览

```
[写代码] 00:14:59
(倒计时结束)
[计时结束] 写代码 · 00:25:00(手动结束)

$ stopwatch stats
今日(2026-11-28):2 次 · 00:35:00
累计:2 次 · 00:35:00

按标签(累计):
  写代码  1 次 · 00:25:00
  会议  1 次 · 00:10:00
```

## ❓ 常见问题

**Q: 数据存哪?**
默认 `~/.stopwatch/sessions.json`,纯本地;`--store` 可按项目分库。

**Q: 忘了开秒表?**
`start --instant --seconds 600 --label 会议` 直接补录。

**Q: 想发布到 PyPI?**
`stopwatch` 是占位名,发布前请在 `pyproject.toml` 换一个未被占用的名字。

## 📁 项目结构

```
stopwatch/
├── .github/workflows/ci.yml   # CI:三系统 × Python 3.9-3.13(补录冒烟)
├── src/stopwatch/
│   ├── core/
│   │   ├── timer.py           # HH:MM:SS 渲染(纯函数)
│   │   └── sessions.py        # 会话 JSON 存储(原子写入)
│   └── cli.py                 # 命令行入口
├── tests/                     # 12 个单元测试
└── pyproject.toml
```

## 🧪 开发与测试

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## 🗺 路线图

- [ ] 暂停 / 继续多段计时
- [ ] `--at` 补录指定开始时刻
- [ ] 与 quicktodo 联动:按待办开秒表

## 📄 许可证

[MIT](LICENSE) —— 可自由使用、修改与分发。

---

*同系列项目:[PyToolBox](https://github.com/JAKE1266/py-toolbox) · [CashBook](https://github.com/JAKE1266/cashbook) · [gitdash](https://github.com/JAKE1266/gitdash) · [DevBox](https://github.com/JAKE1266/devbox) · [csvq](https://github.com/JAKE1266/csvq) · [cjktable](https://github.com/JAKE1266/cjktable) · [duviz](https://github.com/JAKE1266/duviz) · [httpoke](https://github.com/JAKE1266/httpoke) · [mdown](https://github.com/JAKE1266/mdown) · [msite](https://github.com/JAKE1266/msite) · [crony](https://github.com/JAKE1266/crony) · [pomo](https://github.com/JAKE1266/pomo) · [termplot](https://github.com/JAKE1266/termplot) · [filewatch](https://github.com/JAKE1266/filewatch) · [packpeek](https://github.com/JAKE1266/packpeek) · [statline](https://github.com/JAKE1266/statline) · [difftool](https://github.com/JAKE1266/difftool) · [wordfreq](https://github.com/JAKE1266/wordfreq) · [hexview](https://github.com/JAKE1266/hexview) · [quicktodo](https://github.com/JAKE1266/quicktodo) · [envcheck](https://github.com/JAKE1266/envcheck) · [ipcalc](https://github.com/JAKE1266/ipcalc) · [quickjournal](https://github.com/JAKE1266/quickjournal) · [csv2md](https://github.com/JAKE1266/csv2md) · [namecase](https://github.com/JAKE1266/namecase)*
