# TikTok Content Testing and Product Video Planner

> 从“AI 视频分镜生成”升级为“TikTok 内容测试与运营增长”：先判断产品和账号，再测试 Hook，最后把胜出的 Hook 扩成可生产的视频方案。

这个 Skill 面向 TikTok / Reels / 抖音 / 视频号的带货内容闭环。它仍然保留原有 AI 视频生产能力：产品保真、即梦/Jimeng、Veo 分镜提示词、参考视频拆解、剪映/CapCut 剪辑执行表和成片验收。新的默认流程会把运营判断层放在完整分镜之前。

## 默认流程

产品输入后，默认不要直接生成完整 15 秒广告。先输出：

1. `product_tiktok_fit_score`
2. 账号 / 市场 / 品类判断
3. 受众偏好假设
4. `hook_testing_matrix`
5. `tiktok_native_score` / `ad_like_score` / `ai_detection_risk`
6. `posting_test_plan`
7. `comment_operations`
8. 数据复盘指标

换句话说，默认先生成 Hook 测试矩阵和运营测试计划，不直接生成完整广告。

只有当用户明确要求“生成完整视频方案”“扩展某个 Hook”“写完整分镜”时，才进入原有 15 秒脚本、分镜提示词、本地化文案和剪辑执行表。

## 触发方式

- “这个视频只有 200 播，怎么办？”
- “这个产品适不适合 TikTok？”
- “先帮我测 10 个 Hook，不要写完整视频”
- “我要做美国 TikTok Shop 新号，帮我起号”
- “这条视频是不是太像广告、AI 感太强？”
- “帮我写置顶评论和评论回复话术”
- “我有 views/likes/comments/completion_rate，帮我复盘”
- “从 Hook 矩阵里选第 3 个，扩成 15 秒视频”

## 能力模块

| 模块 | 交付物 |
|---|---|
| 产品适配度 | `product_tiktok_fit_score`、评分维度、最强角度、最弱角度、推荐内容类型 |
| Hook 测试 | `hook_testing_matrix`，默认至少 10 个 4-6 秒测试 Hook |
| 低播放诊断 | `low_view_diagnosis`、卡点阶段、缺失数据、5 个重做版本、`kill_iterate_scale_decision` |
| 账号冷启动 | 账号定位、目标人群、内容支柱、前 30 条视频、7/14/30 天计划 |
| 原生感检查 | `tiktok_native_score`、`ad_like_score`、`ai_detection_risk`、`quality_check` |
| 评论区运营 | `pinned_comment`、`reply_bank`、`comment_bait`、回复评论视频候选 |
| 发布测试 | `posting_test_plan`、每日变量、追踪指标、kill / iterate / scale 规则 |
| AI 视频生产 | 15 秒脚本、即梦/Veo 分镜提示词、本地化文案、剪辑执行表、合规提醒 |

## 低播放诊断模式

当用户提到“播放少”“只有 200 播”“没流量”“不起号”“发了没人看”“完播差”“点赞少”“转化差”时，优先进入低播放诊断，不要直接继续生成新广告。

合格输出至少包含：

- `low_view_diagnosis`
- `likely_failure_stage`
- `missing_metrics`
- `immediate_fix`
- `next_5_tests`
- `kill_iterate_scale_decision`

诊断规则见 `references/low-view-diagnosis.md`。

## 账号冷启动计划

新号默认围绕一个品类 / 人群 / 需求场景建立标签，不混品类，不全发硬广。前 30 条建议结构：

- 10 条痛点 / 场景内容
- 10 条 Hook 测试内容
- 5 条测评 / 对比内容
- 5 条评论回复 / 信任内容

模板见 `references/account-cold-start-playbook.md`。

## 文件结构

```text
tiktok-product-video/
  SKILL.md
  README.md
  LICENSE
  agents/
    openai.yaml
  evals/
    evals.json
  examples/
    pet-grooming-brush-brazil.md
    basketball-socks-us-tiktok.md
  references/
    product-market-fit-check.md
    hook-testing-matrix.md
    low-view-diagnosis.md
    account-cold-start-playbook.md
    ai-native-quality-check.md
    comment-operations.md
    posting-test-plan.md
    operational-output-template.md
    controlled-generation-framework.md
    failure-modes-cheatsheet.md
    seedance2-multimodal.md
    video-deconstruction.md
    working-notes.md
    deep-playbook.md
  scripts/
    check_evals.py
    validate_operational_outputs.py
    video_deconstruct.py
```

## 添加新的市场 playbook

在 `references/` 下新增类似 `market-us.md`、`market-brazil.md` 的文件，并在 `SKILL.md` 的 `Reference Loading` 中说明何时读取。市场 playbook 建议包含：

- 目标语言和本地表达禁忌
- 常见 TikTok 内容语气
- 合规风险
- 价格带和信任背书偏好
- 常见评论问题
- CTA 和话题标签建议

## 添加新的品类 playbook

在 `references/` 下新增类似 `category-pet.md`、`category-kitchen.md` 的文件，并在 `SKILL.md` 中补充路由说明。品类 playbook 建议包含：

- 高适配产品特征
- 低适配风险
- 常用 Hook 类型
- 证明方式
- 评论区问题库
- 不建议使用的夸张承诺

## 运行 evals

```bash
python scripts/check_evals.py
```

如果你的环境只有 `python3`：

```bash
python3 scripts/check_evals.py
```

该脚本会检查 Skill 入口、运营 references、eval 数量、eval 输出字段、原视频生产资源和 ffmpeg/ffprobe 可用性。ffmpeg/ffprobe 只影响参考视频拆解，不影响普通运营策划。

## 检查运营输出字段

默认检查 `SKILL.md`、`README.md`、`evals/evals.json` 和运营输出模板：

```bash
python scripts/validate_operational_outputs.py
```

也可以检查某个示例输出或目录：

```bash
python scripts/validate_operational_outputs.py examples/pet-brush-operational-test-plan.md
python scripts/validate_operational_outputs.py path/to/output.md
```

至少检查这些字段：

- `product_tiktok_fit_score`
- `hook_testing_matrix`
- `low_view_diagnosis`
- `tiktok_native_score`
- `posting_test_plan`
- `comment_operations`
- `quality_check`

## 安装

发布到 GitHub 后：

```bash
npx skills add bufujiugan/tk
```

## 继续扩展运营模块

扩展时优先遵守三点：

1. 不要删除原有 AI 视频分镜、产品保真、参考视频拆解、剪辑执行表能力。
2. 新运营能力先放进 `references/`，再在 `SKILL.md` 里加按需加载规则。
3. 每次新增模式都要补 `evals/evals.json`，并让 `expected_output` 至少包含一个可检查的字段名。
