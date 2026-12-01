> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 图生视频

给一张首帧图，让模型推演出后面几十帧。相比文生视频，它多了「图像条件」这条链路，画面主体和构图由首帧锁死。

<div class="fig-scroll">

![图生视频工作流](/svg/case-img2video.svg)

</div>

## 链路拆解

```
UNETLoader ─→ ModelSamplingSD3 ─ MODEL ─┐
CLIPLoader ─ CLIP ─→ 正向 / 反向 ───────┤
VAELoader ── VAE ───────────────────────┼─→ WanImageToVideo ─→ KSampler ─→ VAEDecode ─→ CreateVideo ─→ SaveVideo
CLIPVisionLoader ─→ CLIPVisionEncode ───┤        ↑
LoadImage ─ IMAGE ──────────────────────┘   start_image
```

关键是中间那个 [WanImageToVideo](/nodes/03/WanImageToVideo.md)，它干的是「拼装」的活：

- 输入文本条件、VAE、首帧图、可选的视觉编码
- 输出**改写后的** positive / negative，以及已经带好首帧信息的 latent

所以 `KSampler` 的四个输入全部来自它，不再直接用 `CLIPTextEncode` 的输出。这是最容易接错的地方。

`ModelSamplingSD3` 不是必须的，但视频模型普遍需要调 `shift`（默认 3.0）来控制采样偏移，接一个更稳。

## 参数

**WanImageToVideo**

| 参数                   | 默认                   | 说明                    |
| -------------------- | -------------------- | --------------------- |
| `width` / `height`   | 832 × 480            | 首帧会被缩放到这个尺寸           |
| `length`             | 81                   | 帧数，81 @ 16fps ≈ 5 秒   |
| `batch_size`         | 1                    | 保持 1                  |
| `start_image`        | 接 `LoadImage`        | 首帧，必接                 |
| `clip_vision_output` | 接 `CLIPVisionEncode` | WAN 2.2 这类模型需要，老模型可留空 |
| `ref_pad_image`      | 一般留空                 | 参考填充图，特定模型才用          |

**ModelSamplingSD3**：`shift` 默认 3.0，画面过曝或运动过猛时往 5.0 调，太死板就往 2.0 调。

**KSampler**：`steps` 20、`cfg` 5、`sampler_name` `uni_pc`、`denoise` 1.0。

**CreateVideo**：`fps` 16（对应 length 81 → 5 秒）。

## 首帧图怎么选

决定成败的不是提示词，是那张起始图：

- **主体居中、构图稳定**：模型会沿着这个构图往后推，构图越乱越容易崩。
- **分辨率别太大**：反正会被缩到 832 × 480，传 4K 图只是浪费内存。
- **避免大面积极端光**：纯黑背景或强逆光容易让运动发散。
- **首帧和提示词要对得上**：图里是一个人站着，提示词却写奔跑，结果通常是人物抽帧。

提示词只描述**运动**和**氛围**，不要再描述画面里已经有的东西：

```
camera slowly pushes in, hair moving in the wind, soft afternoon light
```

## 常见坑

**视频几乎不动** —— 提示词里没有运动描述，或者 `shift` 设得太高。补上 `camera slowly zooms in` 这类句子。

**第一帧和原图差很多** —— `WanImageToVideo` 的 `width`/`height` 和原图比例不一致，被强行拉伸。改成和原图一致的比例。

**KSampler 接不上 positive** —— 必须用 `WanImageToVideo` 输出的 positive，不能用 `CLIPTextEncode` 的。这一步错了不会报错，但首帧完全不生效。

**显存扛不住 81 帧** —— 先把 `length` 降到 33 试，再降分辨率。视频显存基本是线性涨的。

**合成出来的视频没有声音** —— `CreateVideo` 的 `audio` 输入留着就行，纯图生视频本来就没音轨，需要的话用 `LoadAudio` 接进来。

## 变体

- **首尾帧控制**：换 `WanFirstLastFrameToVideo`，可以同时给起始和结束画面，适合做转场。
- **长视频**：单次生成有帧数上限，长片要分段生成再拼接，段与段之间用上一段的末帧当下一段的首帧，能保持连贯。
- **加 LoRA 控制风格**：和图片一样，LoRA 夹在 `UNETLoader` 和 `ModelSamplingSD3` 之间。
