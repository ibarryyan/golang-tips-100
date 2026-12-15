# experts/go-tips-curator

「Go 小技巧主编」专家包的源码，供 WorkBuddy 专家中心使用。它是 `skills/go-tips` 的角色化封装：同一个技能，加上编辑视角、判断口径和交付标准。

## 与 skill 的分工

| | `skills/go-tips` | `experts/go-tips-curator` |
|---|---|---|
| 解决的问题 | 这件事**怎么做** | 这件事**谁来做** |
| 内容 | 索引、脚本、写作骨架 | 人设、方法论、输出规范，并内嵌该 skill |
| 依赖 | 无 | 必须内嵌 skill 才能读仓库文件 |

专家本身不主动访问文件系统，只有配备 Skill 时才能在授权下读写文件。因此专家包**必须自带一份 skill**，这也是 `skills/go-tips/` 会在这里再出现一次的原因。

## 两个副本如何保持一致

`experts/go-tips-curator/skills/go-tips/` 是 `../../skills/go-tips/` 的副本，由同步脚本守门：

```bash
# 仓库根目录执行
python3 tools/sync_skill.py --check   # 比对，有差异返回 1
python3 tools/sync_skill.py --sync    # 仓库 -> 专家包 + 本机安装
```

**改 skill 一律改 `../../skills/go-tips/`**，不要改这里的内嵌副本，否则下次同步会被覆盖。

## 安装到本机

```bash
EXPERT_DIR=~/.workbuddy/plugins/marketplaces/my-experts/plugins
cp -R experts/go-tips-curator "$EXPERT_DIR/"
python3 init_expert.py go-tips-curator --type agent --path "$EXPERT_DIR"
```

`init_expert.py` 来自 WorkBuddy 内置的 expert-manager skill。安装后可在专家中心的「我的专家」里找到。

不建议用软链接：官方的 `validate_expert.py` 会把软链接解析为真实路径，从而判定「专家不在专家目录下」，包校验不通过。

## 结构

```
experts/go-tips-curator/
├── .codebuddy-plugin/
│   └── plugin.json        # 元数据：name / 分类 / 展示信息 / 快捷提问
├── agents/
│   └── go-tips-curator.md # 人设与工作流，真正决定行为的文件
├── skills/
│   └── go-tips/           # 内嵌 skill（副本，见上）
├── avatars/
│   └── expert.png         # 512×512，≤500KB
└── README.md
```

`plugin.json` 的几个硬约束：`tags` 与 `quickPrompts` 各固定 3 个，`defaultInitPrompt` 必须等于 `quickPrompts` 第一条，`displayDescription` 中文 40–50 字，`name` 与 `plugin` 相同且创建后不可改。

## 分类

`categoryId` 为 `02-Engineering`。虽然产出物是文章，但服务对象是开发者、内容内核是技术，按官方「主要输出物和服务对象」的判定顺序落在工程类。
