# 更新记录 Changelog

## [Unreleased]

## [0.1.0] - 2026-12-12

首次公开。First public release.

- 从零搭建复刻工作台的教程：开始前、阶段 1–7、接口说明、卡住了怎么办、做完对一遍，共 11 节，附离线阅读页 `course/index.html` 和三份练手素材（AI 生成的参考片、商品图，接口说明）。
- 新增「阶段 5：废片自查与自动重出」：代码先查时长、画幅、黑边，再让单独的「挑刺」调用抽帧和商品图比对（颜色、形状、Logo 或图案、数量、不能变的细节）；常见废片清单和对应的补充约束；不合格时补约束自动重出，有次数和花费上限，开始前先报价；自查合格率和 90% 合格线。此章尚未从空文件夹实测。
- 原「验收导出」「改成你的」「接口说明」「卡住了怎么办」「做完对一遍」顺延为 06–10，阶段编号和交叉引用随之更新；验收、排错、核对清单里补上自查相关的几条。
- 加 `scripts/build_course.py`，改完各章 Markdown 后重新生成阅读页。

- Course for building a local AI video-replica workbench with Codex, from an empty folder; offline reader page and AI-generated practice materials.
- New chapter 5 "defect self-check and capped auto-retry": mechanical checks in code, a separate checker call comparing sampled frames to the product photo, a defect-to-constraint table, retry and spending caps, and a 90% pass-rate line. Not yet tested end to end.
