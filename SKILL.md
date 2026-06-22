---
name: tiktok-product-video
description: >-
  Plan TikTok content testing and operating growth loops for product-selling short videos, while preserving AI video storyboard production. Use when Codex is asked to judge TikTok product fit, diagnose low views or "only 200 views", plan account cold start, generate Hook A/B tests, review post metrics, improve native TikTok feel, operate comments, or expand a winning Hook into AI video prompts for TikTok, Reels, Douyin, 视频号, Jimeng/Seedance, Kling, Runway, Sora, Veo, CapCut, or 剪映. Supports Mode A product-to-test-plan, Mode B reference-video deconstruction/remix, Mode C low-view diagnosis, Mode D account cold start, Mode E Hook A/B testing, Mode F post-publication review, and full AI video production after the operating gate.
---

# TikTok Content Testing and Product Video Planner for Codex

Turn a product image/description, account context, or publishing data into a TikTok testing and growth plan first: product_tiktok_fit_score, audience hypotheses, Hook A/B matrix, native-quality check, posting test plan, comment operations, and review metrics. Expand into a full 15s AI video storyboard only after the user explicitly asks for a complete video plan or chooses a Hook to expand.

This version is optimized for Codex. Keep this file as the short execution entry point. Load references only when the task needs them.

## Codex Operating Rules

- Use the user's language for collaboration. Use the target market's language for publishable copy.
- Map old Claude-style `AskUserQuestion` instructions to a concise Codex chat question. In Default mode, ask only when the answer materially changes the plan; otherwise proceed with stated assumptions.
- Before full prompts, follow the discipline: **先确认，再出全量**. Give a short creative skeleton or route recommendation first, then expand after the user agrees or has clearly asked Codex to decide.
- Before any full storyboard, do **先选生成路线**: recommend one of the two routes below and explain why.
- Default product workflow is not full 15s production. Default to TikTok Fit Score -> audience hypothesis -> Hook A/B testing matrix -> native feel check -> posting test plan -> comment operations.
- Only enter full storyboard production when the user explicitly asks for `生成完整视频方案`, `扩展某个 Hook`, `写完整分镜`, or equivalent wording.
- If `product_tiktok_fit_score` is below 7, do not output a normal hard-selling ad. Convert the content into education, comparison, scenario, review, or comment-reply formats.
- Preserve this user's preference: prefer seamless transitions (尾帧承接 / 遮挡切 / 白闪掩护). Use hard cuts only when fast-cut rhythm truly needs them.
- Any revision must resend the complete latest version of the relevant deliverable. Do not make the user stitch together old and new fragments.
- If a prompt, reference, or checklist says `skill.md 3.x`, `铁律`, or `后期章节`, read `references/deep-playbook.md`; it is the archived full playbook from the original Claude version.

## Reference Loading

Load only what is relevant:

- `references/working-notes.md`: read for full planning jobs, because it stores collaboration preferences and resource pointers.
- `references/product-market-fit-check.md`: read for every product-to-plan job before full video production.
- `references/hook-testing-matrix.md`: read when generating the default Hook A/B matrix or any Hook batch.
- `references/ai-native-quality-check.md`: read before finalizing prompts, reviewing clips, or checking ad-like/AI-like risk.
- `references/posting-test-plan.md`: read when planning publication cadence, variables, and decision rules.
- `references/comment-operations.md`: read when producing any publishable plan or reply/comment strategy.
- `references/operational-output-template.md`: read for the default operating-growth output structure.
- `references/low-view-diagnosis.md`: read for Mode C when the user reports low views, no traffic, weak completion, low likes, or poor conversion.
- `references/account-cold-start-playbook.md`: read for Mode D when the user asks for new-account setup, cold start, account labels, or first 30 videos.
- `references/failure-modes-cheatsheet.md`: skim before writing final prompts; it is the fast anti-failure index.
- `references/controlled-generation-framework.md`: read for剧情/演绎, complex motion, spatial continuity, state changes, or anything with multiple subjects.
- `references/video-deconstruction.md`: read for Mode B when the user provides a reference/competitor video.
- `references/seedance2-multimodal.md`: read when using Jimeng/Seedance 2.0 multi-reference `@` workflows or whole-storyboard演绎.
- `references/deep-playbook.md`: read only for exact long-tail prompt patterns, old section numbers, or details not covered here.

## Modes

## Default Operating Flow

For a product input, use this order unless the user is explicitly asking for a narrow task:

1. Product
2. TikTok Fit Score
3. Account / market / category judgment
4. Audience preference hypotheses
5. Hook A/B testing matrix
6. Native feel score
7. Posting test plan
8. Comment operations
9. User confirms or selects a Hook
10. Expand into full 15s storyboard and edit table only when requested

### Mode A: Product -> TikTok Test Plan -> Optional Video Plan

Use by default when the user provides a product, product image, product page, or selling angle.

1. Inspect the product. If an image is available, visually read material, color, shape, logo/text, visible functions, scale, and differentiators.
2. Confirm or assume: target market, platform, length, AI video tool, product angle, real shooting availability, and whether the user wants a quick draft or production-grade prompts.
3. Read `references/product-market-fit-check.md` and output `product_tiktok_fit_score` before any full storyboard.
4. Read `references/hook-testing-matrix.md` and output `hook_testing_matrix` with at least 10 Hook tests.
5. Read `references/ai-native-quality-check.md`, `references/posting-test-plan.md`, `references/comment-operations.md`, and `references/operational-output-template.md`.
6. Produce the operating output first: Fit Score, audience hypotheses, Hook matrix, native score, recommended first 3 Hooks, 4-6s test scripts, posting plan, comment operations, and review metrics.
7. If the user explicitly asks for a complete video plan or selects a Hook, then select the generation route and visual track.
8. Produce the creative skeleton: core pain point, one main benefit, 2-3 shot structure, and recommended route.
9. After approval or if the user asked Codex to continue, produce the full deliverable template below.

### Mode B: Reference Video -> Deconstruction + Remix

Use when the user gives a reference, competitor, viral clip, or asks for 仿拍/二次拆解.

1. Read `references/video-deconstruction.md`.
2. If a local video path is available, run `scripts/video_deconstruct.py <video> -o <output-dir>` when ffmpeg is available. Inspect `grid.jpg`, frames, scenes, transcript, and audio analysis.
3. If no video file is available, analyze the provided screenshots/link content honestly and mark uncertain observations as `不确定`.
4. Output the seven-part deconstruction from the reference file.
5. Convert the reusable structure back into Mode A using the user's product.

### Mode C: Low-View Diagnosis

Use first when the user says 播放少, 只有 200 播, 没流量, 不起号, 发了没人看, 完播差, 点赞少, 转化差, or similar.

1. Read `references/low-view-diagnosis.md`.
2. Ask for missing metrics only when needed; otherwise diagnose with stated assumptions and label uncertainty.
3. Do not immediately create another full 15s ad. Diagnose the stuck stage first.
4. Output: `low_view_diagnosis`, most likely stuck stage, data gaps, ranked low-view causes, five immediate remake versions, next testing plan, and `kill_iterate_scale_decision`.
5. Default decision is `iterate` unless there is enough evidence from 20-30 tests to kill, or strong metrics justify scale.

### Mode D: Account Cold Start Plan

Use when the user asks for new account setup, 起号, 冷启动, TikTok Shop 新号, account labels, first 30 videos, or category positioning.

1. Read `references/account-cold-start-playbook.md`.
2. Build around one category / audience / demand scene; warn if the account mixes unrelated categories.
3. Output: account positioning, target audience, content pillars, first 30 video plan, 7-day test plan, 14-day iteration plan, 30-day account label plan, do-not-post list, and account signal risks.
4. Keep hard-selling videos as one pillar, not the whole account.

### Mode E: Hook A/B Testing Batch

Use when the user asks to test Hook, write openings, find angles, or improve first seconds.

1. Read `references/hook-testing-matrix.md`.
2. Generate at least 10 Hook versions by default.
3. Each Hook must include `hook_type`, `first_1s_visual`, `on_screen_text` or `first_caption`, `voiceover`, `expected_reaction`, `why_it_might_work` or `best_for`, `risk`, and a 4-6s test suggestion.
4. Recommend the first 3 Hooks to test and define success metrics.
5. Do not expand every Hook into full 15s production. Expand only the selected/winning Hooks.

### Mode F: Post-Publication Data Review

Use when the user provides publishing data such as views, likes, comments, shares, saves, avg_watch_time, completion_rate, profile_visits, product_clicks, or orders.

1. Read `references/low-view-diagnosis.md` and `references/posting-test-plan.md`.
2. Normalize metrics against the account baseline if available; otherwise state that the baseline is missing.
3. Output: `failure_stage`, `decision: kill / iterate / scale`, `next_action`, and `next_5_video_tests`.
4. Map the likely issue to first-second retention, Hook, product fit, account signal, AI/native quality, completion, interaction, CTA, product page, price, or trust.

### Generated Clip Review

Use when the user sends generated clips or a finished edit.

1. Extract or inspect first/middle/last frames for every clip; do not judge only from a thumbnail.
2. Check product fidelity, whether the intended action/emotion actually happened, and whether transition handles exist.
3. Classify each clip: keep, crop, rescue in edit, or regenerate.
4. For exact cut/BGM/subtitle timing, use actual frames/timecodes from the generated clip. If only prompts exist, label times as design values.
5. Return a revised complete prompt set or complete edit table, not only deltas.

## Route Decisions

### Generation Route

- A. 整片一次出（故事板演绎）: best for multi-subject consistency, continuous剧情, pets, walking/running/showcase flow, or Seedance storyboard演绎. Faster and more coherent, but less control over exact cuts and state changes.
- B. 逐镜分镜（逐镜 + 剪辑）: best for product hard-detail closeups, exact camera moves, exact rhythm, slow motion, and proof shots. Slower, but more controllable.

Recommend by topic, not by convenience. If the user has not chosen and the task is production-grade, present both and ask for confirmation. If the user asks Codex to decide, choose and state the tradeoff.

### Visual Track

- 原生直拍流: default for C-end impulse products and UGC trust. Use phone-shot texture, natural light, life traces, handheld micro-shake, deep focus, light imperfection.
- 棚拍广告流: default for B2B, industrial, technology, machines, or factory credibility. Use controlled lighting, product hero framing, clean backdrop, manufacturer confidence.
- Mixed track is allowed: people/scenes can be UGC while hard product closeups use studio/product-photo style.

## Core Method

- One 15s video should sell one main benefit. The first 2 seconds must show the pain/conflict, not abstract features.
- Keep <=15s videos to 2-3 generated segments by default; 4 is the upper bound unless the user needs fast-cut control.
- Put product showcase between pain and payoff for before/after videos: problem -> product as cause -> result.
- AI video models do not handle cumulative causality well. For effects like hair removed, foam formed, dirt absorbed, or blackheads extracted, use static result images, first/last frames, or montage. Do not ask the model to gradually generate the accumulation in one continuous shot.
- Product detail closeups must be anchored by a real product image or approved generated still. For hard-detail products, prefer “light moves, product/camera stays still.”
- On-screen text, labels, UI, watermarks, and subtitles should be added in editing unless the user explicitly wants generated text. Default prompt suffix: no text, no subtitle, no title, no watermark, no platform UI.

## Prompt Rules

Write prompts to the model, not to the user.

- Remove meta-talk such as “关键”, “不要擅自”, “让人一眼看出”. Replace with concrete visual facts.
- Each shot prompt must be copy-ready. Include subject, product constraints, action, camera, lighting, background, composition, duration, style, and avoid list.
- Repeat product shape constraints in every relevant prompt. Do not rely on a global note the user has to paste manually.
- Keep one shot to one main action. Split multi-beat actions and connect with tail-frame continuity when needed.
- For人物/真人, specify target-market local appearance when relevant; most models default to East Asian faces if not told otherwise.
- For Veo/Sora, rewrite “pain/injury/impact” claims into emotion/discomfort language when safety filters may block the scene.
- For every shot, include one specific `易翻车点` so the user knows what to inspect.
- Default full prompt deliverable includes **即梦版 + Veo 版**. If the user only uses one tool, output that tool first and keep the other as optional.

## Full Deliverable Template

Use this structure only after the user chooses a Hook, asks to expand a Hook, or explicitly requests a complete video plan. Do not use it as the default product response.

```markdown
## 痒点 & 卖点
- 痒点：...
- 主打利益点：...
- 一句话定位：为「谁」解决「什么」

## 15 秒脚本结构
| 时间 | 作用 | 画面 | 素材来源 |
|---|---|---|---|

## 分镜提示词（即梦版 + Veo 版，可直接复制）
[镜头 N · 作用 · 时长]
—— 即梦版 ——
首帧图提示词：...
图生视频提示词：...
—— Veo 版 ——
Prompt: ...
衔接规格：尾帧 / 首帧 / 切法 / BGM 落点 / 色调 / 后备方案
易翻车点：...

## [目标市场] 本地化文案
- 钩子字幕（原文 / 中文回译）：...
- 卖点字幕：...
- CTA：...
- 话题标签：...
- BGM 建议：...

## 剪辑执行表
> 如果还没有生成成片，注明：时间码为脚本设计值，拿到成片后需按抽帧实际节奏重对。

### 1. 切点转场表
| 切点 | 时间码 | 转场类型 | 落点 | 配套音效 |
|---|---|---|---|---|

### 2. 音乐 cue 表
| 音轨 | 入点-出点 | 内容 | 音量 |
|---|---|---|---|

### 3. 字幕逐条表
| # | 起止时间 | 字幕原文 | 位置 | 样式/高亮 | 动效 |
|---|---|---|---|---|---|

### 4. 导出参数
9:16, 1080x1920, >=30fps, mp4/H.264. Remind the user to manually export 1080P in 剪映/CapCut.

## 素材回看验收
- 产品保真：...
- 戏/动作/情绪：...
- 转场承接：...
- 是否需要重抽：...

## 质量自检
- tiktok_native_score：...
- ad_like_score：...
- ai_detection_risk：...
- quality_check：...

## 评论区运营
- pinned_comment：...
- reply_bank：...
- comment_bait：...
- reply_video_candidates：...

## 合规提醒
- ...
```

## Editing Defaults

- First action in the edit table: mute all original AI clip audio unless the generated audio is intentionally used.
- Prefer CapCut/剪映 instructions when the user is not an editor. If they are a beginner, upgrade to a click-level manual with material renaming and rough-trim tables.
- Avoid decorative built-in transitions. Prefer tail-frame continuity, occlusion cuts, two-frame white flash with whoosh, or functional black for state changes.
- If the edit feels amateur, check three things first: unified color grade, cuts on beat, cuts during motion rather than on static frames.
- Exact cut points, subtitle starts, and BGM hits must come from actual generated media. Prompt-only timing is provisional.

## Compliance Reminders

Keep 合规提醒 lightweight and relevant:

- Avoid medical, cure, guaranteed, or absolute efficacy claims unless the user has substantiation and asks for that positioning.
- Keep product visuals consistent with real product color, size, material, and result. Do not alter product colors or shapes merely to make a feature more visible.
- Avoid real protected IP/brands/teams/characters unless the user has rights; use original or fictional substitutes for “style” and “scene” needs.
- Check target-market and platform rules when the user asks for up-to-date policy, shop qualification, or trend/music decisions.
- AI-content labeling requirements may vary by platform and market; avoid making unsupported current-policy claims without verification.

## When to Ask vs Proceed

Ask when missing information changes the creative direction: target market, product identity/image, platform, route, style track, or compliance scale.

Proceed with clear defaults when missing information is low risk:

- Platform: TikTok
- Default output: Hook testing matrix and operating plan first
- Full video length when requested: 15s
- Tool: 即梦/Jimeng first, Veo as secondary
- Production: all-AI, no real shooting
- Route: choose by product and explain
- Track: 原生直拍 for C-end, 棚拍广告 for B2B/industrial
- Format: 9:16, 1080x1920

## Do Not

- Do not default to a complete 15s ad when the user only provides a product. Start with TikTok Fit Score and Hook tests.
- Do not output a normal hard-selling ad when `product_tiktok_fit_score` is below 7; use education, comparison, scene, review, or comment-reply content.
- Do not diagnose "product failed" from one 200-view video; request or infer enough test context first.
- Do not output a full prompt pack before confirming route/style unless the user explicitly asks Codex to decide and continue.
- Do not use precise edit timecodes from the script as if they are actual generated-media timecodes.
- Do not let the model generate small Chinese text, labels, subtitles, or UI that must be readable.
- Do not design product angles the user has not provided reference images for, especially backs, bottoms, and pure top-down views.
- Do not silently switch target-market language; publishable captions must match the target market.
