> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 文生视频

视频模型和图片模型的结构差别不在「多了什么」，而在**一次采样的是一个批次的多帧 latent**。理解这一点，链路就很好懂了。

<div class="fig-scroll">

![文生视频工作流](/svg/case-text2video.svg)

</div>

## 链路拆解

```
UNETLoader ─ MODEL ────────────┐
CLIPLoader ─ CLIP ─→ 正向/反向 ─┼─→ KSampler ─ LATENT ─→ VAEDecode ─ IMAGE ─→ CreateVideo ─ VIDEO ─→ SaveVideo
VAELoader ── VAE ──────────────┤                              ↑
EmptyHunyuanLatentVideo ───────┘                          同一份 VAE
```

和文生图的三处差异：

1. **模型是拆开加载的**：视频模型通常是 `diffusion_models`（扩散主干）+ `text_encoders`（文本编码）+ `vae` 三份文件，分别用 `UNETLoader`、`CLIPLoader`、`VAELoader` 加载，而不是一个 checkpoint 全包。
2. **空 latent 换成视频版**：`EmptyHunyuanLatentVideo` 这类节点多一个 `length`（帧数）参数，输出的 latent 本身就是多帧的。
3. **结尾多了合成**：`VAEDecode` 出来的是 IMAGE 批次，`CreateVideo` 才把它按 `fps` 合成视频，最后 `SaveVideo` 落盘。

## 参数

**EmptyHunyuanLatentVideo**

| 参数                 | 默认        | 说明                    |
| ------------------ | --------- | --------------------- |
| `width` / `height` | 848 × 480 | 视频模型通常有训练分辨率，别乱改      |
| `length`           | 25        | 帧数。25 帧 @ 24fps ≈ 1 秒 |
| `batch_size`       | 1         | 一次生成几段，显存大户，保持 1      |

**KSampler**

| 参数             | 推荐                 | 说明              |
| -------------- | ------------------ | --------------- |
| `steps`        | 20 \~ 30           | 视频比图片更容易在步数不足时抖 |
| `cfg`          | 5 \~ 7             | 视频模型 cfg 一般比图片低 |
| `denoise`      | 1.0                | 文生视频满值          |
| `sampler_name` | `euler` / `uni_pc` | 视频常用 euler，速度优先 |

**CreateVideo**

| 参数      | 推荐          | 说明                 |
| ------- | ----------- | ------------------ |
| `fps`   | 24（默认 30）   | 必须和 `length` 一起算时长 |
| `audio` | 留空          | 有声模型才接             |
| `codec` | `none` / 按需 | 交给 SaveVideo 决定也可以 |

**SaveVideo**

`format` 选 `mp4`，`codec` 选 `h264`。输出在 `output/video/` 目录下。

## 时长怎么算

```
时长（秒） = length ÷ fps
```

| length | fps | 时长      |
| ------ | --- | ------- |
| 25     | 24  | ≈ 1.0 s |
| 33     | 24  | ≈ 1.4 s |
| 49     | 24  | ≈ 2.0 s |
| 81     | 16  | ≈ 5.0 s |

帧数不是随便填的，很多视频模型对 `length` 有对齐要求（4 的倍数或 8n+1），填了不支持的值会直接报错或产生闪烁。**先用默认值跑通**，再往上加。

## 常见坑

**一跑就爆显存** —— 视频的显存和 `length` 成正比。先把 `length` 砍到 17 或 25，分辨率降到 480p，跑通了再往上加。

**输出是几十张图，不是视频** —— 忘了接 `CreateVideo`，或者 `SaveVideo` 接到了 IMAGE 上。IMAGE 批次不会自动变成视频。

**视频一卡一卡的** —— `fps` 和生成时假设的不一致。`length` 25 帧硬塞进 24fps 只有 1 秒，看着就像卡顿。

**模型加载报错说找不到 CLIP** —— `CLIPLoader` 的 `type` 参数要选对（不同视频模型对应不同文本编码器类型），选错会加载失败或语义完全错乱。

**画面崩坏、结构乱飞** —— `cfg` 给太高。视频模型对 cfg 很敏感，6 以上就容易过曝和扭曲。

## 变体

- **图生视频**：见 [下一个案例](/cases/img2video.md)，用首帧图约束运动。
- **加运动强度控制**：部分模型有 `VideoLinearCFGGuidance` 之类的引导节点，调低会让运动更平缓。
- **首尾帧控制**：`WanFirstLastFrameToVideo` 这类节点可以指定起始和结束画面，适合做转场。
