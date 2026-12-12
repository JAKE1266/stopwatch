# stopwatch

> 零依赖的正计时秒表:单行刷新、Ctrl+C 结束并入账、标签统计。
> 与 [pomo](https://github.com/JAKE1266/pomo)(番茄钟倒计时)是一对。

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen)
![Tests](https://img.shields.io/badge/tests-13%20passing-success)

## ✨ 特性

- ⏱ **正计时**:单行刷新 `[标签] HH:MM:SS`(小时数不封顶)
- 🛡 **中断入账**:Ctrl+C 按实际时长记录,急事走人也不留空白
- 🏷 **标签统计**:今日与累计的次数 / 总时长,按标签汇总
- 💾 **本地存储**:JSON 原子写入;`--store` 随意分库
- 🔕 **零打扰**:无网络、无后台进程
- 🧪 **13 个单元测试**;GitHub Actions 构建真实 wheel 后于三系统 × 三 Python 版本 CI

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
├── .github/workflows/ci.yml   # CI:构建真实 wheel,三系统 × Python 3.9-3.13 离线安装验证
├── src/stopwatch/
│   ├── core/
│   │   ├── timer.py           # HH:MM:SS 渲染(纯函数)
│   │   └── sessions.py        # 会话 JSON 存储(原子写入)
│   └── cli.py                 # 命令行入口
├── tests/                     # 13 个单元测试 + 已安装冒烟脚本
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

*同系列项目:[PyToolBox](https://github.com/JAKE1266/py-toolbox) 多功能工具箱 · [CashBook](https://github.com/JAKE1266/cashbook) 命令行记账本 · [gitdash](https://github.com/JAKE1266/gitdash) Git 终端仪表盘 · [DevBox](https://github.com/JAKE1266/devbox) 前端开发工具箱 · [csvq](https://github.com/JAKE1266/csvq) SQL 查 CSV · [cjktable](https://github.com/JAKE1266/cjktable) CJK 排版微库 · [duviz](https://github.com/JAKE1266/duviz) 磁盘占用可视化 · [httpoke](https://github.com/JAKE1266/httpoke) HTTP 调试工具 · [mdown](https://github.com/JAKE1266/mdown) Markdown→HTML · [msite](https://github.com/JAKE1266/msite) 静态文档站 · [crony](https://github.com/JAKE1266/crony) cron 表达式解析 · [pomo](https://github.com/JAKE1266/pomo) 番茄钟 · [termplot](https://github.com/JAKE1266/termplot) 终端数据图表 · [filewatch](https://github.com/JAKE1266/filewatch) 目录变更监控 · [packpeek](https://github.com/JAKE1266/packpeek) 压缩包检查与安全解压 · [statline](https://github.com/JAKE1266/statline) 统计摘要 · [difftool](https://github.com/JAKE1266/difftool) 文本差异 · [wordfreq](https://github.com/JAKE1266/wordfreq) 词频统计 · [hexview](https://github.com/JAKE1266/hexview) 十六进制查看器 · [quicktodo](https://github.com/JAKE1266/quicktodo) 待办清单 · [envcheck](https://github.com/JAKE1266/envcheck) .env 校验 · [ipcalc](https://github.com/JAKE1266/ipcalc) 子网计算器 · [quickjournal](https://github.com/JAKE1266/quickjournal) 速记日志 · [csv2md](https://github.com/JAKE1266/csv2md) CSV→Markdown · [namecase](https://github.com/JAKE1266/namecase) 命名风格转换 · [dirsinc](https://github.com/JAKE1266/dirsinc) 目录增量同步 · [wordwrap](https://github.com/JAKE1266/wordwrap) 按显示宽度换行 · [mdtoc](https://github.com/JAKE1266/mdtoc) Markdown 目录生成 · [checksum](https://github.com/JAKE1266/checksum) 批量校验和 · [gitignore-gen](https://github.com/JAKE1266/gitignore-gen) .gitignore 模板 · [filefind](https://github.com/JAKE1266/filefind) 文件搜索 · [filedupe](https://github.com/JAKE1266/filedupe) 重复文件查找 · [passgen](https://github.com/JAKE1266/passgen) 密码/口令生成 · [logparse](https://github.com/JAKE1266/logparse) 访问日志分析 · [batchrename](https://github.com/JAKE1266/batchrename) 批量重命名 · [srttool](https://github.com/JAKE1266/srttool) SRT 字幕工具 · [unitconv](https://github.com/JAKE1266/unitconv) 单位换算 · [csvlint](https://github.com/JAKE1266/csvlint) CSV 数据校验 · [datecalc](https://github.com/JAKE1266/datecalc) 日期计算 · [jsonfmt](https://github.com/JAKE1266/jsonfmt) JSON 格式化 · [colortool](https://github.com/JAKE1266/colortool) 颜色换算与对比度 · [codec](https://github.com/JAKE1266/codec) 编解码工具 · [emoji](https://github.com/JAKE1266/emoji) emoji 处理*
