# Operational Output Template

Use this template as the default output for product-to-video planning. Only add the full 15s storyboard after the user explicitly asks for a complete video plan or selects a Hook to expand.

## Default Output

```markdown
## TikTok Fit Score
- product_tiktok_fit_score: ...
- strongest_angle: ...
- weakest_angle: ...
- recommended_content_type: ...
- do_not_use_angle: ...
- reason: ...

## 受众偏好假设
| audience_segment | likely_pain | content_preference | proof_needed | comment_trigger |
|---|---|---|---|---|

## Hook A/B 测试矩阵
## hook_testing_matrix
| # | hook_type | first_1s_visual | first_caption | voiceover | expected_reaction | risk | 4-6s_test_script |
|---|---|---|---|---|---|---|---|

## 原生感评分
- tiktok_native_score: ...
- ad_like_score: ...
- ai_detection_risk: low / medium / high
- quality_check: ...

## 推荐先测的 3 个 Hook
1. ...
2. ...
3. ...

## 4-6 秒测试短片脚本
| hook | 0-1s | 1-3s | 3-6s | CTA/interaction |
|---|---|---|---|---|

## 发布测试计划
## posting_test_plan
- 7_day_test_plan: ...
- variables_to_test: ...
- metrics_to_track: ...
- decision_rules: ...

## 评论区运营
## comment_operations
- pinned_comment: ...
- comment_bait: ...
- reply_bank: ...
- reply_video_candidates: ...

## 数据复盘指标
- views
- likes
- comments
- shares
- saves
- avg_watch_time
- completion_rate
- profile_visits
- product_clicks
- orders
```

## Full Video Expansion

Only when the user explicitly asks for a complete video plan or chooses a Hook to expand, append:

```markdown
## 15 秒脚本结构
## 分镜提示词
## 本地化文案
## 剪辑执行表
## 合规提醒
## 质量自检
```

## Mandatory Gate

- If `product_tiktok_fit_score < 7`, do not output a normal hard-selling ad. Convert the direction into education, comparison, scene, review, or comment-reply content.
- If `ad_like_score > 6` or `ai_detection_risk` is `high`, rewrite the visual style before offering production prompts.
- If the user reports low views, use low-view diagnosis before creating more videos.
