## 🚀 Way to AIC | 通往 AI 电商之路
---
### 🌐 官网 Website
- https://waytoaic.com
- https://www.waytoaic.com
---

### 👥 社群招募 Community
`Way to AIC 社群招募 | WaytoAIC.com`

<p align="center">
  <img src="https://github.com/user-attachments/assets/d9f8bbf4-2056-4780-975d-86c885b52bab" width="70%">
</p>

---

### 📣 公众号 WeChat Official Account
`维正 WaytoAIC`

<p align="center">
  <img src="https://github.com/user-attachments/assets/71c71a5c-e68a-4f30-9afb-f2b056619991" width="300">
</p>

---

### 🧠 知识星球 Xiaozhixing
`AI电商之路 WaytoAIC`

<p align="center">
  <img src="https://github.com/user-attachments/assets/9eccef07-0e84-45a7-a415-affcb18c928d" width="200">
  <img src="https://github.com/user-attachments/assets/4e99fbc3-1981-4fee-b113-c9821141102d" width="400">
</p>

---

### 🧩 About Way to AIC

**AIC = AI Commerce**

在 AI 重塑商业的时代，我们希望和每一个拥抱 AI 的卖家：

- 找到场景
- 定义问题
- 积累能力
- 设计系统

共同通往 AI 电商之路。

> Way to AIC 不是教学，不是工具，
> 而是一条所有电商人共同走的进化之路。

### WaytoAIC 理念 | Principles

| 中文 | English |
|---|---|
| 场景先于方法 | Context before method |
| AI 的价值来自真实业务场景，而不是技术本身。 | AI creates value through real business contexts, not through technology alone. |
| 问题先于答案 | Problem before answer |
| 定义问题，比拥有工具更重要。 | Defining the problem matters more than collecting tools. |
| 系统胜过技巧 | System over tricks |
| 技巧是术，系统才是道，决定卖家的上限。 | Tricks are tactical; systems define long-term leverage and ceiling. |
| 共创优于独行 | Co-creation over solo progress |
| 我们相信，真正的进化发生在共同探索的过程中。 | Real evolution happens through shared exploration. |

---

# 从零搭建 AI 视频复刻工作台

照着一条爆款带货视频，换成你自己的商品，批量做出同款短视频。这份教程不给现成代码，而是一组**直接粘贴给 Codex 的口令**：你从一个空文件夹开始，一个阶段一个阶段地贴给自己的 Codex，它写代码、装环境、自己测；你负责看结果、说哪里不对、在花钱前点头。

适合刚开始做 TikTok 带货、没写过代码的人。Windows 和 Mac 都能做。

## 会搭出什么

一个只在你自己电脑上跑的网页工具「复刻工作台」：

1. 传一条参考视频和几张商品图
2. 自动找剪辑点、抽帧，让 AI 看图写分镜
3. 每次生成前先报价，你点确认才花钱；断线、关掉程序都能把原任务找回来，同一条不付两次钱
4. 从生成的视频里抽帧和商品图比对，挑出废片，补上约束再出一次（有次数和花费上限）
5. 逐段验收，加字幕、配音、背景音乐，导出成片和项目包

<p align="center">
  <img src="docs/preview.jpg" width="100%" alt="练手素材：左边 7 帧来自练手参考片（灰色地垫），右边是练手商品图（绿色格纹地垫）">
</p>

上图是教程自带的练手素材：左边是 15 秒的参考片（灰色地垫），右边是要换上去的商品（绿色格纹地垫）。练手的任务就是把片子里的灰地垫换成绿地垫。两份素材都是 AI 生成的。

每个人的 Codex 搭出来的界面不会一模一样，这很正常。教程保证的是功能和规则：先报价再花钱、不重复付费、数据存得住、key 不外泄。

## 要准备什么

| 东西 | 说明 |
|---|---|
| Codex | 桌面版或命令行都行，能正常对话。做这套教程时把权限切到「完全访问」，不然它装依赖、联网都会被拦 |
| Python 3.9 或更新 | 不用先装。第 0 章的「开工体检」会查，没有就带你装 |
| 一把 OpenLux 的 key | 到 api.openlux.ai 注册、充值，新建 key 时**设一个花费上限**，练习设 5 美元就够 |
| 约 1 美元 | 走完前 6 个阶段的生成费用：试通 $0.18、故事板 $0.03、一条 15 秒成片 $0.66，AI 看图每次几美分以内。第 5 阶段的自动重出另算，每次开始前会告诉你最多花多少 |
| 3 GB 硬盘、2 个半小时 | Codex 干活大约半小时，其余是你看和试 |

## 怎么开始

1. **下载**：在本页点 `Code` → `Download ZIP` 解压，或者
   ```bash
   git clone https://github.com/WaytoAIC/video-replica-from-zero.git
   ```
2. **打开教程**：双击 `course/index.html`，离线就能看，每段口令旁边有「复制这段」按钮。也可以直接在 GitHub 上读 [00-开始前](course/00-开始前.md)。
3. **照做**：按第 0 章新建一个**空文件夹**（例如 `D:\video-desk`，不要放桌面），把 `course/素材/` 里的三个文件放进去，key 存进 `key.txt`，先跑「开工体检」，再从阶段 1 开始一段一段粘贴。

不要直接在这个仓库的文件夹里搭，另建一个空文件夹，免得把 key 和生成的视频混进来。

## 目录

| 章 | 做什么 |
|---|---|
| [00 开始前](course/00-开始前.md) | 准备 Codex、Python、key 和练手素材，跑一遍开工体检 |
| [01 先出一条片](course/01-先出一条片.md) | 先不搭页面，在命令行里用 key 出一条 4 秒的片，试通 key、网络和模型 |
| [02 搭页面存数据](course/02-搭页面存数据.md) | 本机网页 + 数据库，传参考片和商品图，关掉再开内容都在 |
| [03 拆镜头写分镜](course/03-拆镜头写分镜.md) | 找剪辑点、抽帧拼图、AI 看图写分镜 |
| [04 页面上生成](course/04-页面上生成.md) | 先报价后生成，断线能找回，同一条不付两次钱 |
| [05 废片自查与重出](course/05-废片自查与重出.md) | 抽帧比对商品、常见废片清单、90% 合格线、补约束自动重出，写的和查的分开 |
| [06 验收导出](course/06-验收导出.md) | 逐段验收，字幕、配音、背景音乐，导出成片和项目包 |
| [07 改成你的](course/07-改成你的.md) | 换自己的商品，加模型、换开头、只看没做好的 |
| [08 接口说明](course/08-接口说明.md) | 给 Codex 看的 OpenLux 接口写法和单价 |
| [09 卡住了怎么办](course/09-卡住了怎么办.md) | 求助话术、最容易踩的坑、Windows 常见问题 |
| [10 做完对一遍](course/10-做完对一遍.md) | 不看 Codex 说「已完成」，自己动手逐条核对 |

## Windows 常见问题

先跑 [00-开始前](course/00-开始前.md) 里的「开工体检」，它会把权限、联网、Python、中文乱码、key 文件名、硬盘这些最常见的卡点提前查一遍。卡住了看 [09-卡住了怎么办](course/09-卡住了怎么办.md) 最后的「Windows 上常见的」对照表，例如：

- 弹出微软商店的 `python` 是空壳，要另装真的 Python，装完关掉 Codex 重开
- 中文变乱码，立刻停下，让它用 UTF-8 重读
- key 存成了 `key.txt.txt`
- 启动文件被 360、火绒拦掉，要把文件夹加进信任

## 费用和数据安全

- **key 只放在 `key.txt` 里。** 不要粘贴到对话里，不要截图，不要写进代码、日志或 git。教程每一阶段都要求 Codex 遵守这一条，页面上也不会有填 key 的地方。
- **新建 key 时设花费上限。** 每次生成前工具都会先报价，你点确认才花钱；提交后没反应不要再点一次，多数时候钱已经扣了，先查原任务。
- **自动重出有上限。** 默认每个片段最多再出 2 次、整个项目最多花 $2，都要你先点头。
- **不要提交 key 和数据。** 用 git 存档前，把 `key.txt`、`.venv`、`data` 写进 `.gitignore`。整个文件夹拷给别人或换电脑，先删掉 `key.txt` 和 `.venv`；导出的项目包里不带 key。
- **素材和成片。** 参考视频只用你有权使用的。画面里演示的效果，你的真货也要做得到；外语台词找当地人听过再发。发布时按平台规则标注 AI 生成内容。
- 模型、价格、接口都会变。[08-接口说明](course/08-接口说明.md) 是 2026-12-10 实测的写法和价格，以 OpenLux 后台账单为准。

## 和 Hypit 的关系

[Hypit](https://github.com/hypit-ai/hypit) 是一个开源项目，用 AI agent 照爆款批量复刻视频，思路和这份教程相近。本教程是从零自己搭的另一条路，**不包含 Hypit 的任何代码或文档**，搭出来的工作台也不依赖它。想用现成的完整工具，可以去看它的仓库；它的许可是带附加条件的 Apache 2.0，商用或对外提供服务前请先读它的 LICENSE。

## 验证到哪一步了

- 阶段 1–4 和 6（教程当时的前 5 个阶段）：让全新的 Codex（Mac 上的命令行版，桌面版没试过）从空文件夹照着做了两轮，都真出了片，每轮 Codex 干活约半小时；查询中途断网、生成途中关掉程序，都能取回原任务，没有重复付费。第二轮之后又补了几条规则，没有再完整重跑。
- Windows：搭好的成品在 Windows 上验证过启动、中文读写、字幕导出和依赖安装（用的是假 key）；**没有在 Windows 上用 Codex 从零搭过，也没有在 Windows 上真提交过生成**。
- 阶段 5「废片自查与重出」是后加的，**还没有从空文件夹实测过**。
- 阶段 7 的几个可选项只写了口令，没有跑过。

碰到对不上的地方，欢迎提 Issue，写清在哪一阶段、贴了哪段、看到了什么。

## 维护

改了 `course/` 里任何一章，跑一次：

```bash
python3 scripts/build_course.py
```

它会重新生成 `course/index.html`，并把 `08-接口说明.md` 同步一份到 `course/素材/接口说明.md`。只用 Python 标准库。

## English

**Build an AI "viral video replica" workbench from scratch with Codex.** This repo is a step-by-step course in Chinese, written as prompts you paste into your own Codex. Starting from an empty folder, Codex builds a local web tool: upload a reference video and product photos, detect cuts, let a vision model write the shot list, see the price before every paid generation, recover interrupted jobs without paying twice, screen out defective takes by comparing sampled frames against the product photo (with retry and spending caps, and with the writer and the checker kept as separate roles), then review and export the final video with subtitles. Generation runs on the OpenLux API; the full practice run costs about US$1. Open `course/index.html` to read offline. The practice reference video and product image are AI-generated. This course contains no code or documentation from [Hypit](https://github.com/hypit-ai/hypit). Licensed under MIT.

## 许可

[MIT](LICENSE)。练手素材（`course/素材/` 里的参考片和商品图）是 AI 生成的，随本仓库一起按 MIT 提供。

由 [Way to AIC](https://github.com/WaytoAIC) 出品。
