# Creative Skills · 创作工作流

这里有 8 套独立的中文 Skill，覆盖素材整理、分镜、续拍、成片检查、投放命名、AE 分层和 UE 写实制作。每套从自己的 `SKILL.md` 开始。可按需选用，无须一次装齐。

## 按任务选用

| 手头的任务 | 入口 | 交付结果 |
| --- | --- | --- |
| 给城建买量视频命名并做预审 | [city-video-naming](skills/city-video-naming/SKILL.md) | 两级标签、新旧名称表、用词定位、分平台意见 |
| 从参考片整理图生视频指令 | [video-reference-prompts](skills/video-reference-prompts/SKILL.md) | 原片时间、完整图名、按段复制的提示词 |
| 核对多条视频的分镜出图任务 | [storyboard-batch-manifest](skills/storyboard-batch-manifest/SKILL.md) | 导入 CSV、预留编号、原帧和结果映射 |
| 接着上一段最后一帧往下拍 | [last-frame-continuation](skills/last-frame-continuation/SKILL.md) | 尾帧选择、续拍提示词、拼接与复查记录 |
| 查漏帧、后贴不全或角标消失 | [ad-video-delivery-qc](skills/ad-video-delivery-qc/SKILL.md) | 分版本检查表、异常时间码、返修建议 |
| 把参考片做成可换素材的 AE 模板 | [ae-layered-template](skills/ae-layered-template/SKILL.md) | 分层计划、替换关系与工程验收 |
| 按选题整理素材库与重复版本 | [video-library-inventory](skills/video-library-inventory/SKILL.md) | 内容索引、可用片段、重复组和版本差异 |
| 改善 3D 漫游场景的真实感 | [ue-world-realism](skills/ue-world-realism/SKILL.md) | 资产、材质、物理关系、打光和渲染验收 |

## 如何使用

选一个目录，把整个目录连同其中的 `references` 复制到支持 Skill 的客户端技能目录中，保留英文目录名。以 Codex 为例，可放在用户目录下的 `.codex/skills/`。已有同名技能时先比较版本。也可直接让助手读取仓库内指定的 `SKILL.md` 和它引用的文件。

### 示例请求

- `$city-video-naming 先给本批视频出命名预览，保留版本和编号，标出用词时间码，暂不改文件。`
- `$video-reference-prompts 把这条参考片按动作拆段，每段不超过 15 秒，按引用顺序给完整图名，逐段给可复制提示词。`
- `$ad-video-delivery-qc 对照提供的原后贴检查两个成片，列出拼接点、缺失帧和音尾，保留原件。`

## 范围

仅提供工作流说明和两份配套参考。实际看听视频、批量改名、调用生成服务、操作 AE 或渲染 UE 需要对应素材、工具和权限。模型、费用、交付规格及投放规则按任务当时的信息核对。仓库不包含客户素材、生成记录、访问凭据或第三方软件。
