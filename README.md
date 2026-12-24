# Creative Skills · 创作工作流

这里有 9 套可独立使用的中文 Skill。要做一条完整的城建广告，从 [城建广告制作](skills/city-ad-workflow/SKILL.md) 开始。只处理手头某个环节，可以直接选下面的专项技能。

## 试做一条双版本广告

> $city-ad-workflow 帮我把早高峰堵车做成 30 秒广告。分别从外卖员和顾客的视角写前 4 秒，共用后面的修路实录。保留最后 3 秒原后贴，给我两版分镜和 30 fps 剪辑单，暂不生成素材。

[示例剪辑单](skills/city-ad-workflow/assets/timeline.csv) 中两版都从第 120 帧切入实录，第 810 帧接原后贴，成片各 900 帧。在仓库根目录用 Python 3.9 或更高版本运行下方命令可检查表格。脚本仅用标准库，无需联网。

```sh
python skills/city-ad-workflow/scripts/check_timeline.py skills/city-ad-workflow/assets/timeline.csv --fps 30 --total-frames 900 --outro-frames 90
```

## 按任务选用

| 手头的任务 | 入口 | 交付结果 |
| --- | --- | --- |
| 从一个民生问题做出多版广告 | [city-ad-workflow](skills/city-ad-workflow/SKILL.md) | 冲突开头、玩法段、分镜、剪辑单与帧数检查 |
| 给城建买量视频命名并做预审 | [city-video-naming](skills/city-video-naming/SKILL.md) | 两级标签、新旧名称表、用词定位、分平台意见 |
| 从参考片整理图生视频指令 | [video-reference-prompts](skills/video-reference-prompts/SKILL.md) | 原片时间、完整图名、按段复制的提示词 |
| 核对多条视频的分镜出图任务 | [storyboard-batch-manifest](skills/storyboard-batch-manifest/SKILL.md) | 导入 CSV、预留编号、原帧和结果映射 |
| 接着上一段最后一帧往下拍 | [last-frame-continuation](skills/last-frame-continuation/SKILL.md) | 尾帧选择、续拍提示词、拼接与复查记录 |
| 查漏帧、后贴不全或角标消失 | [ad-video-delivery-qc](skills/ad-video-delivery-qc/SKILL.md) | 分版本检查表、异常时间码、返修建议 |
| 把参考片做成可换素材的 AE 模板 | [ae-layered-template](skills/ae-layered-template/SKILL.md) | 分层计划、替换关系与工程验收 |
| 按选题整理素材库与重复版本 | [video-library-inventory](skills/video-library-inventory/SKILL.md) | 内容索引、可用片段、重复组和版本差异 |
| 改善 3D 漫游场景的真实感 | [ue-world-realism](skills/ue-world-realism/SKILL.md) | 资产、材质、物理关系、打光和渲染验收 |

## 如何使用

下载或克隆仓库后，从 `skills/` 选一个或多个技能，将各自的完整目录复制到客户端的技能目录，保留英文目录名及其子目录。以 Codex 为例，复制后的入口应形如 `~/.codex/skills/city-ad-workflow/SKILL.md`。已有同名技能时先比较版本。也可以直接让助手读取本地仓库里指定的 `SKILL.md` 和它引用的文件。

### 示例请求

- `$city-video-naming 先给本批视频出命名预览，保留版本和编号，标出用词时间码，暂不改文件。`
- `$video-reference-prompts 把这条参考片按动作拆段，每段不超过 15 秒，按引用顺序给完整图名，逐段给可复制提示词。`
- `$ad-video-delivery-qc 对照提供的原后贴检查两个成片，列出拼接点、缺失帧和音尾，保留原件。`

## 范围

仓库提供工作流、中文调用示例、项目标签与 UE 参考、剪辑单模板和只读检查脚本。剪辑单通过检查后，仍要对照真实媒体验收。实际看听视频、批量改名、调用生成服务、操作 AE 或渲染 UE 需要对应素材、工具和权限。模型、费用、交付规格及投放规则按任务当时的信息核对。仓库不包含客户素材、生成记录、访问凭据或第三方软件。
