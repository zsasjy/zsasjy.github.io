> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 高清放大 · 二次采样

小图直接拉分辨率会得到重复的肢体和糊掉的脸。正确做法是先按模型原生尺寸出图，再分两步放大：**潜空间放大 + 二次采样**，最后视需要再叠一道模型放大。

<div class="fig-scroll">

![高清放大工作流](/svg/case-upscale.svg)

</div>

## 链路拆解

这条链路分三段，每段解决不同问题：

```
① 出图       EmptyLatent 1024 ─→ KSampler（denoise 1.0）─→ LATENT
② 潜空间放大  LatentUpscale ×1.5 ─→ KSampler（denoise 0.5）─→ LATENT
③ 出图 + 精修 VAEDecode ─→ ImageUpscaleWithModel（4x）─→ SaveImage
```

**第一轮**按模型训练尺寸出图（SDXL 用 1024，SD1.5 用 512\~768），保证结构正确。

**第二轮**把 latent 放大 1.5 倍再采样一次，`denoise` 给 0.5 左右 —— 这一轮才是真正增加细节的地方，它让模型在新的更大画布上重新画一遍，而不是简单插值。

**第三轮**是可选的模型放大（ESRGAN 之类），只做锐化和纹理增强，不改变构图。

## 参数

**LatentUpscale**

| 参数                 | 推荐                    | 说明                            |
| ------------------ | --------------------- | ----------------------------- |
| `width` / `height` | 原尺寸 × 1.5             | 一次别超过 2 倍，容易崩                 |
| `upscale_method`   | `bicubic` 或 `lanczos` | 插值算法，差异不大，`nearest-exact` 会更硬 |
| `crop`             | `disabled`            | 保持完整画面，不裁切                    |

**第二轮 KSampler**

| 参数        | 推荐           | 说明                                  |
| --------- | ------------ | ----------------------------------- |
| `denoise` | 0.45 \~ 0.55 | 低于 0.4 等于没加细节，高于 0.65 会改构图          |
| `steps`   | 20 \~ 25     | 二轮不需要太多步                            |
| `cfg`     | 6 \~ 7       | 建议略低于首轮，避免过锐                        |
| 其余        | 与首轮完全一致      | model / positive / negative 必须复用同一套 |

**ImageUpscaleWithModel**

模型放 `models/upscale_models`，`UpscaleModelLoader` 加载后接进 `upscale_model`。4x 模型输出会非常大，后面通常再加一个 `ImageScale` 缩回目标尺寸。

## 显存账要先算

第二轮的分辨率是首轮的 2.25 倍（1.5²），显存占用大致也按这个量级涨：

| 首轮          | 二轮 latent   | 显存风险          |
| ----------- | ----------- | ------------- |
| 512 × 768   | 768 × 1152  | 8G 卡基本能跑      |
| 1024 × 1024 | 1536 × 1536 | 12G 起步，建议 fp8 |
| 1024 × 1536 | 1536 × 2304 | 16G 以上，或分块放大  |

爆显存先降 `batch_size`（保持 1），再降放大倍率到 1.3，最后才考虑换量化模型。

## 常见坑

**二轮之后脸崩了** —— `denoise` 太高，模型在大画布上重新构图。降到 0.45。

**放大后细节没变多，只是变糊** —— 说明二轮的 `denoise` 太低（0.2 以下），等于纯插值。抬到 0.5。

**模型放大后出现网格纹** —— 用了 4x 模型又强行拉到 8x，纹理被过度生成。换成 2x 模型或降低倍率。

**整个流程很慢** —— 二轮步数给到 40 没必要，20 步配合 `karras` 就够，时间省一半画质几乎无差。

## 变体

- **只做模型放大**：去掉二轮采样，出图直接进 `ImageUpscaleWithModel`。快，但细节不会增加，只是变清晰。
- **分块放大**：超大图用 `Image Crop` 切块 → 逐块放大 → `Image Stitch` 拼回，显存友好但接缝要处理。
- **接图生图微调**：放大后如果某些区域不满意，接 [局部重绘](/cases/inpaint.md) 单独修，比整张重跑便宜。
