# Git 同步说明

这套工作流建议用 Git 同步项目文件，用 Git LFS 或网盘同步大视频素材。

## 推荐同步内容

- brief 模板与项目 brief
- 自动化脚本
- prompt 模板
- workflow 说明
- vertical-short 模板
- 不含大素材的样例工程

## 不建议直接进普通 Git 的内容

- 原始视频素材
- 导出成片
- HyperFrames 渲染中间文件
- `node_modules`

这些文件可能很大，GitHub 普通仓库不适合长期保存。需要跨电脑同步素材时，优先使用：

- Git LFS
- iCloud Drive / Dropbox / Google Drive
- NAS 或移动硬盘

## 在另一台电脑恢复

```bash
git clone <你的仓库地址>
cd <仓库目录>
bash scripts/setup_macos.sh
bash scripts/00_check_environment.sh
```

然后把素材放回 `inbox/assets/`，即可继续生成和导出。
