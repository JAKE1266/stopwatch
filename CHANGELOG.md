# 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 格式,
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [1.0.0] - 2026-11-28

### 新增
- `start` 正计时单行刷新(HH:MM:SS);Ctrl+C 结束并入账
- `--label` 标签;会话 JSON 存储(临时文件 + 原子替换);`--store` 自定义路径
- `--instant --seconds N` 直接补录(测试 / 演示)
- `stats`:今日与累计次数 / 时长,按标签汇总;`--json` 输出
- 13 个单元测试;GitHub Actions 构建真实 wheel 后于三系统 × 三 Python 版本 CI(补录冒烟)

### 修复
- CLI 标准流统一 UTF-8,旧编码控制台(如英文 Windows 的 cp1252)下中文输出不再崩溃

### 改进
- CI 构建真实 wheel 并离线安装,在仓库外运行已安装冒烟与全部测试;新增 cp1252 控制台回归测试
- sdist 包含更新日志与测试文件
