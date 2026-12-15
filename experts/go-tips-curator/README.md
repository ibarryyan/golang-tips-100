# Go Tips Curator · Go 小技巧主编

《Go小技巧&易错点100例》专栏的编审角色，负责选题查重、编号分配、按既定结构成稿与一致性校验。

## 类型

Agent 型（单个 AI 专家）

## 功能

围绕 `golang-tips-100` 仓库，提供三种能力：

1. **选题查重** —— 在 120 条已发布知识点里定位主题，判断是完全重复、部分重叠还是空白，给出最接近的已有编号。
2. **成稿** —— 从下一个可用编号起分配（当前为 121），按已发布 44 篇归纳的结构写正文，代码示例可从 `code/code_NN/` 复用。
3. **一致性巡检** —— 核对 README 进度表、`code/` 目录、编号三者，指出历史遗留的不一致。

依赖内嵌的 `go-tips` skill（`skills/go-tips/`）访问仓库文件。专家本身不主动读取文件系统。

## 使用示例

- 帮我查一下 map 遍历无序这个点在这个专栏里是否已经写过，如果有，告诉我最接近的编号和它的角度。
- 按专栏既定结构写下一篇，主题是 sync.Map 的误用场景，编号从下一个可用编号开始。
- 帮我巡检一遍仓库一致性，检查 README 进度表、code 目录和编号有没有对不上的地方。

## 头像

头像由 AI 生成，位于 `avatars/expert.png`（512×512，353KB）。如需替换，要求：

- 格式：PNG（推荐）或 JPG
- 尺寸：512×512 px
- 大小：单张不超过 500KB

## 安装

本仓库内的目录是**源码**，用符号链接挂到本机专家目录即可：

```bash
ln -s "$(pwd)/experts/go-tips-curator" \
  ~/.workbuddy/plugins/marketplaces/my-experts/plugins/go-tips-curator
```

然后再注册一次：

```bash
python3 init_expert.py go-tips-curator --type agent \
  --path ~/.workbuddy/plugins/marketplaces/my-experts/plugins
```

不建链接、直接复制目录也可以（那样改仓库里的文件不会同步到本机专家，需要重新拷贝）。

## 打包分享

```bash
zip -r go-tips-curator.zip go-tips-curator/
```

## 内嵌 skill 的索引重建

`skills/go-tips/` 是 `../../skills/go-tips/` 的副本（专家包必须自带 skill 才能读仓库）。两者由同步脚本保证一致，**改 skill 请改仓库根下的 `skills/go-tips/`**，再同步过来：

```bash
# 在仓库根目录执行
python3 tools/sync_skill.py --to-expert
```

索引本身由仓库 README 生成。README 有改动后需要重建：

```bash
# 在仓库根目录执行
python3 skills/go-tips/scripts/build_index.py --repo . \
  --json-out skills/go-tips/references/tips-index.json \
  --md-out skills/go-tips/references/tips-index.md
```

重建后同步到专家包（`--to-expert`）。
