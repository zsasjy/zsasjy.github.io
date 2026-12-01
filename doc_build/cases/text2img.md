> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 文生图 · 含 LoRA

从一句提示词到一张成品图，中间多插一个 LoRA 加载器。这是所有工作流的母版，其他案例都是在它上面加东西。

<div class="fig-scroll">

![文生图 + LoRA 工作流](/svg/case-text2img.svg)

</div>

## 链路拆解

比默认工作流多了一个 [LoraLoader](/nodes/01/LoraLoader.md)，它夹在模型加载器和采样器之间：

```
CheckpointLoaderSimple ─ MODEL ─→ LoraLoader ─ MODEL ─→ KSampler.model
                       └ CLIP ──→ LoraLoader ─ CLIP ──→ CLIPTextEncode.clip
```

关键点：**LoRA 同时改模型和 CLIP**，所以两个输出都要接。只接 MODEL 的话，提示词里这个 LoRA 的触发词不会生效，效果会明显打折。

如果要叠多个 LoRA，就是把 LoraLoader 一个一个串起来，前一个的输出接后一个的输入，权重各自独立。

## 节点清单

| 节点                                                            | 作用      | 本案例取值                                    |
| ------------------------------------------------------------- | ------- | ---------------------------------------- |
| [CheckpointLoaderSimple](/nodes/01/CheckpointLoaderSimple.md) | 加载底模    | 任意 SD1.5 / SDXL 模型                       |
| [LoraLoader](/nodes/01/LoraLoader.md)                         | 叠加风格或人物 | `strength_model` 0.8，`strength_clip` 0.8 |
| [CLIPTextEncode](/nodes/03/CLIPTextEncode.md) ×2              | 正反向提示词  | 见下方                                      |
| [EmptyLatentImage](/nodes/04/EmptyLatentImage.md)             | 画布尺寸    | 512 × 768                                |
| [KSampler](/nodes/02/KSampler.md)                             | 采样      | `steps` 28，`cfg` 7                       |
| [VAEDecode](/nodes/04/VAEDecode.md)                           | 潜空间转像素  | 用底模自带的 VAE                               |
| [SaveImage](/nodes/05/SaveImage.md)                           | 存图      | 前缀 `case/text2img`                       |

## 参数

**KSampler**

| 参数             | 值          | 理由                     |
| -------------- | ---------- | ---------------------- |
| `seed`         | 先随便填，跑通后固定 | 固定后才能对比别的改动            |
| `steps`        | 28         | 20 以下容易出糊图，40 以上基本不涨画质 |
| `cfg`          | 7          | 低于 5 不听话，高于 9 发灰发硬     |
| `sampler_name` | `dpmpp_2m` | 平衡好，配合 karras 特别稳      |
| `scheduler`    | `karras`   | 低步数下细节更足               |
| `denoise`      | 1.0        | 文生图必须满值，别动             |

**LoraLoader**

| 参数               | 值           | 说明                   |
| ---------------- | ----------- | -------------------- |
| `lora_name`      | 选你的 LoRA 文件 | 放在 `models/loras`    |
| `strength_model` | 0.7 \~ 0.9  | 越高越像 LoRA，超过 1.0 容易崩 |
| `strength_clip`  | 同 model 或略低 | 只管文本侧，影响触发词强度        |

## 提示词怎么写

正向要带上 LoRA 的触发词（作者一般会在模型页写明），没有触发词这个 LoRA 等于白挂：

```
masterpiece, best quality, 1girl, silver hair, blue eyes,
cinematic lighting, upper body, looking at viewer
```

反向固定一组通用的就够用：

```
lowres, bad anatomy, bad hands, extra fingers, watermark, text
```

LoRA 权重调不动时，先确认触发词在不在，再调 `strength`，最后才怀疑模型本身不兼容。

## 常见坑

**LoRA 完全没效果** —— 九成是只接了 MODEL 没接 CLIP，或者是没写触发词。两个都查一下。

**画面糊成一团** —— LoRA 权重给太高（1.2 以上），降到 0.8 试。

**显存爆了** —— LoRA 本身不吃多少显存，真爆的话是分辨率太大，先把 768 降到 512。

**换了 LoRA 但角色不对** —— 检查底模。SDXL 的 LoRA 挂在 SD1.5 底模上不会报错，但效果会完全错乱。

## 变体

- **不挂 LoRA**：把 LoraLoader 删掉，直接把 Checkpoint 的三个输出接到对应位置，就是最基础的文生图。
- **双 LoRA 叠加**：两个 LoraLoader 串联，风格类给 0.6，人物类给 0.85，总权重别超 1.5。
- **加高清放大**：出图后接 [高清放大案例](/cases/upscale.md) 的二轮采样，画质提升比单纯拉分辨率明显得多。
