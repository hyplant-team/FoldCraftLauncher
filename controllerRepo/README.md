# FCL-Controllers-Slim

FCL 控制器数据仓库的瘦身快照，供新版客户端使用。

## 与 FCL-Controllers 的关系

本仓库是 [FCL-Team/FCL-Controllers](https://github.com/FCL-Team/FCL-Controllers) 的存储格式精简副本：

- 截图与图标由 PNG 转为 WebP（质量 80），图标长边不超过 512px
- 所有 JSON 紧凑化
- 仓库只保留单次快照提交，历史不会随时间膨胀

控制器数据本身（`index.json`、`category.json`、`repo_json/<id>/**` 的目录结构与内容）与原仓库一一对应，仅图片格式不同。

## 目录结构

```
index.json                控制器索引
category.json             分类定义
repo_json/<id>/icon.webp            图标
repo_json/<id>/version.json         版本信息（latest/history）
repo_json/<id>/versions/<code>.json 各版本控制器数据
repo_json/<id>/screenshots/NN.webp  截图
tools/slim.py             从源仓库生成瘦身快照的转换脚本
```

## 同步

同步由 [FCL-Team/FCL-Controllers](https://github.com/FCL-Team/FCL-Controllers) 仓库的 `.github/workflows/sync-slim.yml` 触发，不需要在本仓库操作：

- 源仓库 push 主分支、Issue 关闭/编辑/打标签时，转换并**增量提交**到本仓库，同时推送到 CNB 镜像；
- 每月 1 日把历史压缩为单提交快照（force push），避免历史文件累积。

需要立即同步时，可在源仓库 Actions 页面手动触发 `同步瘦身快照`。
