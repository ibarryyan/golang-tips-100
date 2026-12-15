# skills/go-tips

《Go小技巧&易错点100例》专栏的写作工作台，以 skill 形式组织。它把 `README.md` 的进度表当作数据库，把 `code/` 目录当作已实测样本，用于**选题查重、按既定结构成稿、机械自检**。

## 为什么放在仓库里

`README.md` 的进度表是唯一的编号事实源，`code/` 里的 `.go` 文件是唯一可运行的样本。把 skill 放进同一个仓库，索引就能由脚本从 README 直接生成，不会和仓库脱节；读者克隆仓库即可拿到全部内容，无需额外安装说明。

## 目录

```
skills/go-tips/
├── SKILL.md                      # 触发条件、三种模式、六条硬约束
├── references/
│   ├── tips-index.md             # 由 README 生成的 120 条结构化索引
│   ├── tips-index.json           # 同结构，供程序化使用
│   └── article-structure.md      # 从已发布文章归纳的写作骨架
└── scripts/
    ├── build_index.py            # README -> 索引
    ├── check_article.py          # 草稿自检：编号冲突 / 篇号错位 / 结构缺失
    └── check_index.py            # 仓库一致性巡检（只读）
```

## 用法

**作为 WorkBuddy skill 使用**，把它放进你的 skill 目录：

```bash
ln -s "$(pwd)/skills/go-tips" ~/.workbuddy/skills/go-tips
```

如果不想用软链接，复制也可以，但要记得后续改仓库内容时重新拷贝。

**直接跑脚本**（不需要任何 AI 环境，只要 Python 3）：

```bash
# 巡检仓库：README 进度表 / code 目录 / 编号 三者是否一致
python3 skills/go-tips/scripts/check_index.py --repo .

# 检查一篇草稿
python3 skills/go-tips/scripts/check_article.py --draft 草稿.md --repo .

# README 有改动后重建索引
python3 skills/go-tips/scripts/build_index.py --repo . \
  --json-out skills/go-tips/references/tips-index.json \
  --md-out skills/go-tips/references/tips-index.md
```

脚本全部通过 `--repo` 接收仓库路径，没有硬编码的本机路径，克隆到任何位置都能跑。

## 索引是生成物，不要手改

`tips-index.md` 与 `tips-index.json` 都由 `build_index.py` 从 README 产出。改索引等于改生成物，下次重建就被覆盖，所以**要改就改 README**，然后跑一次重建。

## 已知状态

仓库当前的 120 条编号里有几处历史遗留的表格数据不一致，`check_index.py` 会如实报出，且默认只读、不修改任何文件。修复与否由维护者决定。
