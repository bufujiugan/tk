# Product Market Fit Check

Use this reference before generating a full TikTok product video. The default workflow must score product-platform fit first; do not jump straight to a 15s ad.

## TikTok Fit Score Dimensions

Score each dimension from 1-10:

- `visual_demo_strength`: Can the benefit be shown visually in seconds?
- `pain_point_frequency`: Does the target audience experience the pain often?
- `impulse_buy_potential`: Can the user decide without long research?
- `price_acceptance`: Is the price easy to accept on TikTok Shop or similar commerce flows?
- `novelty_or_contrast`: Is there a visible contrast, surprise, before/after, or new method?
- `comment_trigger`: Will people ask questions, challenge it, compare it, or tag friends?
- `proof_difficulty`: How hard is it to prove the claim credibly? Reverse-score this when calculating.
- `ai_video_feasibility`: Can AI video show the product and use case without shape drift or fake proof?

## Scoring Method

Use a 1-10 final score, not a raw sum:

```text
product_tiktok_fit_score = weighted judgment across the eight dimensions
```

Treat `proof_difficulty` as a risk dimension. If proof is hard, reduce the final score unless the content type is education, comparison, creator test, or comment reply.

## Output Contract

```markdown
## product_tiktok_fit_score
- score: ...
- verdict: strong / test_first / weak_direct_sale

## fit_dimensions
| dimension | score | reason |
|---|---:|---|
| visual_demo_strength | ... | ... |
| pain_point_frequency | ... | ... |
| impulse_buy_potential | ... | ... |
| price_acceptance | ... | ... |
| novelty_or_contrast | ... | ... |
| comment_trigger | ... | ... |
| proof_difficulty | ... | ... |
| ai_video_feasibility | ... | ... |

## strongest_angle
- ...

## weakest_angle
- ...

## recommended_content_type
- strong_sale_video / product_test / comparison / pain_education / scene_story / comment_reply

## do_not_use_angle
- ...

## reason
- ...
```

## Rules

- Score 8-10: can make a strong selling video, but still start with Hook tests before full production.
- Score 6-7: test with review, comparison, pain education, scene content, or comment reply before direct selling.
- Score below 6: do not recommend direct selling videos. Validate demand, change positioning, or choose another product.
- If `product_tiktok_fit_score` is below 7, do not output a normal hard-selling ad. Convert it into education, comparison, scene, review, or comment-reply content.
