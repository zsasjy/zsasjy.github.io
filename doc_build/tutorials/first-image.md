> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 第一个文生图

打开 ComfyUI 时画布上默认就有一张文生图工作流。别急着删，它是最小的完整链路，只有 6 个节点，把这条链路看懂，后面所有复杂工作流都是它的扩展。

## 默认链路的六个节点

![默认文生图工作流的六个节点：模型、文本编码、空 latent 进 KSampler，出图后 VAE 解码再保存](/svg/tutorial-default-workflow.svg)

一句话解释：**模型加载器提供三样东西（模型、文本编码器、VAE），两个提示词编码器把文字变成条件，空 latent 提供画布尺寸，KSampler 把它们揉在一起，VAE 解码成图，最后保存。**

拆开看每个：

| 节点                                                            | 干什么                                        | 关键参数                          |
| ------------------------------------------------------------- | ------------------------------------------ | ----------------------------- |
| [CheckpointLoaderSimple](/nodes/01/CheckpointLoaderSimple.md) | 加载 checkpoint，一次给出 MODEL / CLIP / VAE 三个输出 | `ckpt_name` 选模型               |
| [CLIPTextEncode](/nodes/03/CLIPTextEncode.md)                 | 把自然语言编码成 CONDITIONING                      | `text` 写提示词                   |
| [EmptyLatentImage](/nodes/04/EmptyLatentImage.md)             | 生成一张指定尺寸的空白潜空间图                            | `width` `height` `batch_size` |
| [KSampler](/nodes/02/KSampler.md)                             | 采样器本体，真正「画」的地方                             | 见下一节                          |
| [VAEDecode](/nodes/04/VAEDecode.md)                           | 潜空间转像素图                                    | 一般不用改                         |
| [SaveImage](/nodes/05/SaveImage.md)                           | 存到 `output` 目录                             | `filename_prefix` 文件名前缀       |

## KSampler 的七个数

这张表值得存下来，调图 90% 的时间都在这几个数上打转：

| 参数             | 含义      | 常用值                  | 调大会怎样                              |
| -------------- | ------- | -------------------- | ---------------------------------- |
| `seed`         | 随机种子    | 任意整数                 | 换种子就是换构图，同种子同参数结果可复现               |
| `steps`        | 采样步数    | 20 \~ 30             | 细节更多但收益递减，超过 40 基本无感，只是更慢          |
| `cfg`          | 提示词引导强度 | 6 \~ 8               | 更贴提示词，但过高会发灰、过饱和、构图僵硬              |
| `sampler_name` | 采样算法    | `euler` / `dpmpp_2m` | 不同算法风格差异，`dpmpp_2m` 通常平衡较好         |
| `scheduler`    | 噪声调度    | `normal` / `karras`  | `karras` 常在低步数下出更细腻的结果             |
| `positive`     | 正向条件    | 接正向提示词               | —                                  |
| `negative`     | 反向条件    | 接反向提示词               | —                                  |
| `denoise`      | 重绘强度    | 1.0                  | 文生图保持 1.0；图生图才往下调，0.4\~0.7 是常用改图区间 |

`denoise` 是文生图里唯一「不要动」的参数。它不是「精细度」，是从原图噪声里重画的幅度，文生图本来就是从纯噪声开始，所以必须是 1.0。

## 跑第一张图

1. 在 `CheckpointLoaderSimple` 里选一个模型，没有的话先去 [模型体系与存放](/tutorials/models.md) 放模型。
2. 正向提示词填描述，比如 `a photo of a cat sitting on a windowsill, soft morning light, shallow depth of field`。
3. 反向提示词填不想要的东西，比如 `blurry, low quality, watermark, extra fingers`。
4. `EmptyLatentImage` 设 `512 x 512`（第一次别贪大，先跑通）。
5. `Ctrl + Enter`。

生成完成后图会出现在 `SaveImage` 节点里，同时存到 ComfyUI 目录下的 `output/`。

## 尺寸怎么定

| 目标       | 建议          | 说明                       |
| -------- | ----------- | ------------------------ |
| 试参数      | 512 x 512   | 最快，先看构图对不对               |
| 方图成品     | 768 x 768   | SD1.5 类模型的上限附近           |
| 竖图       | 512 x 768   | 人物半身、手机壁纸                |
| 横图       | 768 x 512   | 场景、风景                    |
| SDXL 类模型 | 1024 x 1024 | 这类模型在 1024 训练，低于它画质会明显下降 |

尺寸最好取 64 的整数倍。非要大图，正确做法是**先按模型原生尺寸生成，再用放大节点放大**，直接拉大分辨率会得到重复的肢体和诡异的构图 —— 因为模型没在那种尺寸上训练过。

## 跑完之后的三个动作

**改一个参数再跑。** 只改 `seed` 看构图变化，只改 `cfg` 看贴合度变化。一次只动一个变量，才知道是谁在起作用。

**存下来。** `Ctrl + S` 存成 JSON，这就是你的第一个工作流文件。别人发你的 `.json` 直接拖进画布就能打开。

**看历史记录。** 底部队列面板的 History 里能看到每次运行的完整参数，调参对照用。

## 常见情况

**生成出来一片黑或者纯噪点。** 检查 `denoise` 是不是被改成 1.0 以下了，或者 `steps` 被设成 1\~2。

**提示词完全没效果。** 检查 CLIP 连线有没有接反：正向接 `positive`，反向接 `negative`，接反了效果会非常怪。

**显存爆了（CUDA out of memory）。** 先把分辨率降到 512，`batch_size` 保持 1，还不够就加 `--lowvram` 重启。

**提示找不到模型。** 模型放错文件夹了，看下一节。

## 下一步

[模型体系与存放](/tutorials/models.md) —— 搞清楚 checkpoint、LoRA、VAE 到底该放哪。
