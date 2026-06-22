# Low View Diagnosis

Use this reference when a TikTok/Reels/Douyin video is stuck around 200 views, has no traffic, weak completion, low likes, poor conversion, or the user asks why an account is not taking off.

## Common 200-View Failure Reasons

1. 前 1 秒没有停留理由：画面没有冲突、结果、异常或人群识别。
2. 前 3 秒钩子弱：用户看不出为什么要继续看。
3. 视频看起来像广告：开头就展示产品、棚拍感过强、没有创作者视角。
4. AI 感太强：人物、手、宠物、产品运动或光影不自然。
5. 账号标签弱：账号混品类、混人群、混场景，系统不知道该推给谁。
6. 产品需求不明显：用户不觉得自己有这个问题，或解决方案不够直观。
7. 画面精致但不像 TikTok 原生内容：构图太完美、背景太干净、节奏像广告片。
8. 发布测试密度不足：只发 1-3 条就判断方向，没有测试足够 Hook。
9. 完播率低：节奏拖、结果出现太晚、信息密度不够。
10. 互动触发弱：没有争议点、评论点、对比点或可回答的问题。
11. CTA 弱：用户看完不知道下一步做什么。
12. 商品页或价格不承接：内容激发兴趣，但商品页信任、价格、评价或物流不能承接。

## Diagnostic Rules

- 播放低 + 点赞低 = 开头 / 账号标签 / 内容包装问题。
- 播放低 + 点赞率高 = 可以复投同结构，测试发布时间和相似 Hook。
- 完播低 = 开头后节奏拖、结果出现太晚。
- 完播高 + 点击低 = 内容有趣但卖点 / CTA 弱。
- 点击高 + 成交低 = 商品页、价格、信任背书问题。
- 评论多但质疑多 = 信任问题，需要证据、对比、真实测评。
- 收藏高点击低 = 用户有兴趣但未决策，需要清单、教程、对比内容。

## Missing Metrics Checklist

Ask for or infer the missing metrics before making a strong diagnosis:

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
- video_length
- posting_time
- account_age
- last_10_video_views
- product_price

## Output Template

```markdown
## low_view_diagnosis
- 当前最可能不是“产品已失败”，而是：...
- 播放卡住阶段：...

## likely_failure_stage
| 排名 | 阶段 | 判断依据 | 需要补的数据 |
|---|---|---|---|
| 1 | first_1s_retention / hook / account_signal / ai_native / completion / cta / product_page | ... | ... |

## missing_metrics
- ...

## immediate_fix
1. 重写前 1 秒：...
2. 降低广告感 / AI 感：...
3. 换内容包装：...
4. 调整 CTA：...
5. 增加评论触发：...

## next_5_tests
| # | 测试版本 | 变量 | 4-6s 开头 | 成功指标 |
|---|---|---|---|---|

## kill_iterate_scale_decision
- decision: kill / iterate / scale
- reason: ...
- next_action: ...
```

## Decision Guidance

- `kill`: 连续 20-30 条内容测试后，多个 Hook、内容类型、发布时间都弱，且评论/收藏/点击没有需求信号。
- `iterate`: 绝大多数低播放场景默认先 iterate，尤其是只发了少量视频或缺关键数据。
- `scale`: 播放、完播、互动、点击至少两个核心指标明显高于账号均值，再扩同结构、同人群、同卖点。
