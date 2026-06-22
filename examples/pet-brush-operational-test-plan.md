# Pet Brush Operational Test Plan

## TikTok Fit Score

- product_tiktok_fit_score: 8.1
- strongest_angle: messy pet hair removal shown in one clear pass
- weakest_angle: exaggerated grooming claims are easy to distrust
- recommended_content_type: product_test / comparison / comment_reply
- do_not_use_angle: medical skin-care or guaranteed pet comfort claims
- reason: visual demo is strong, but proof must look real and native.

## 受众偏好假设

| audience_segment | likely_pain | content_preference | proof_needed | comment_trigger |
|---|---|---|---|---|
| long-hair pet owners | mats and loose hair | fast before/after | one-pass closeup | "Does it hurt?" |
| busy apartment owners | hair on sofa/clothes | cleanup scene | hair pile result | "Where to buy?" |

## Hook A/B 测试矩阵

## hook_testing_matrix

| # | hook_type | first_1s_visual | first_caption | voiceover | expected_reaction | risk | 4-6s_test_script |
|---|---|---|---|---|---|---|---|
| 1 | 痛点夸张型 | hand lifts a clump from couch | "Your sofa is not the problem" | "It's the brush you use." | pet owners stop to compare | too negative | couch hair -> brush pass -> hair collected |
| 2 | 结果先行型 | clean fur line after one pass | "One pass. Look." | "I did not expect this much hair." | curiosity | proof may look fake | one pass closeup -> hair pile |
| 3 | 评论质疑型 | comment bubble recreated in edit | "Does it pull?" | "Let's test that slowly." | trust questions | needs gentle motion | slow brush pass -> pet relaxed |

## 原生感评分

- tiktok_native_score: 8
- ad_like_score: 4
- ai_detection_risk: medium

## quality_check

| check | risk | fix |
|---|---|---|
| too_polished | medium | use handheld phone framing and room mess |
| product_shape_drift | medium | anchor every closeup with real product still |
| no_reason_to_watch_first_second | low | open on hair pile or skeptical comment |

## 推荐先测的 3 个 Hook

1. 结果先行型
2. 评论质疑型
3. 痛点夸张型

## 4-6 秒测试短片脚本

| hook | 0-1s | 1-3s | 3-6s | CTA/interaction |
|---|---|---|---|---|
| 结果先行型 | show clean fur line | one slow brush pass | hair pile in palm | "Would your pet sit still for this?" |

## 发布测试计划

## posting_test_plan

- 7_day_test_plan: test 2-3 hooks per day before expanding into 15s videos.
- variables_to_test: first_1s_visual, proof_format, creator_persona, CTA.
- metrics_to_track: views, likes, comments, shares, saves, avg_watch_time, completion_rate, profile_visits, product_clicks, orders.
- decision_rules: iterate until at least 20-30 tests; scale only after above-baseline completion and comments.

## 评论区运营

## comment_operations

- pinned_comment: "Want a slow close-up test on long-haired cats or dogs first?"
- comment_bait: "Drop your pet breed and I'll test the hardest coat type next."
- reply_bank: price, where to buy, shipping, proof, competitor comparison, usage, best for, not for.
- reply_video_candidates: "Does it hurt?", "Works on long hair?", "Brush vs normal comb".

## 低播放诊断占位

## low_view_diagnosis

- Not triggered for this planning example. If the first posts stop around 200 views, diagnose first_1s retention, Hook strength, account signal, AI/native risk, completion, CTA, and product page fit before making more full ads.
- kill_iterate_scale_decision: iterate until enough Hook tests exist.
