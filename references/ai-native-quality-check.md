# AI Native Quality Check

Use this reference before publishing a prompt pack, generated clip, or finished edit. The goal is to reduce ad-like and AI-like signals so the video feels native to TikTok.

## Required Scores

Every video plan or reviewed clip should output:

- `tiktok_native_score`: 1-10
- `ad_like_score`: 1-10
- `ai_detection_risk`: low / medium / high

## Checklist

Check these failure signals:

- `too_polished`
- `cinematic_lighting`
- `showroom_background`
- `fake_text`
- `unnatural_face`
- `floating_motion`
- `product_shape_drift`
- `impossible_hand`
- `unnatural_pet`
- `overly_clean_scene`
- `weak_creator_pov`
- `no_reason_to_watch_first_second`

## Output Template

```markdown
## quality_check
| check | risk | fix |
|---|---|---|

## tiktok_native_score
- score: ...
- reason: ...

## ad_like_score
- score: ...
- reason: ...

## ai_detection_risk
- risk: low / medium / high
- reason: ...
- rewrite_required: yes / no
```

## Rewrite Rules

- If `ad_like_score > 6`, rewrite the video into a more native UGC style.
- If `ai_detection_risk` is `high`, reduce cinematic lighting and add phone-shot texture, handheld micro-shake, life traces, imperfect framing, creator POV, and real-use context.
- TikTok C-end products default to 原生直拍流, not 棚拍广告流.
- Add captions and UI-like text in editing. Do not ask the AI video model to generate small readable text.
- Keep product detail shots grounded in real product images or approved stills.
