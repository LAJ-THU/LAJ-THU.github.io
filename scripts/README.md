# 飞书 → Hugo & 微信公众号 一键同步指南

使用 [import_feishu.py](./import_feishu.py)（纯 Python 标准库，零依赖），将飞书文档一键导入为符合 BlueArctic 规范的 Hugo Page Bundle（自动生成 frontmatter、自动提取标签与摘要、自动重命名并拷贝图片、修复图片路径）。

## 方式一：飞书导出 `.zip` 一键导入（最稳定，零配置）

在飞书文档右上角点击 **「…」→ 导出为 → Markdown**（得到一个 `.zip` 压缩包），然后运行：

```bash
cd /Users/liuanji/Desktop/website/ananke_web

python3 scripts/import_feishu.py ~/Downloads/你的文章.zip \
  --wechat "https://mp.weixin.qq.com/s/你的公众号链接" \
  --tags "binder,BoltzGen"
```

- 导入后自动生成 `content/zh/literature/<文章标题>/index.md` 与 `images/fig_01.png` 等图片。
- 想先预览不写入文件，加 `--dry-run`。
- 想导入后顺便自动 `git commit`，加 `--commit`。

## 方式二：配合 `feishu2md` 直接用飞书链接导入

如果本地已安装并配置好 [`feishu2md`](https://github.com/Wsine/feishu2md)：

```bash
python3 scripts/import_feishu.py \
  --url "https://xxx.feishu.cn/docx/xxxxxxxx" \
  --wechat "https://mp.weixin.qq.com/s/你的公众号链接" \
  --commit
```

## 同步到微信公众号（30 秒排版）

1. 打开开源微信排版器 [md.doocs.org](https://md.doocs.org/)（或文颜 Wenyan）。
2. 将刚生成的 `index.md` 内容拖入，选定固定的「冰蓝」主题，点击 **复制** 粘贴到微信公众号后台即可。
3. 公众号发布后，把文章链接填回 `index.md` 的 `externalLink` 字段并 `git push origin main`，网站即自动更新并带上「去公众号阅读 →」按钮。
