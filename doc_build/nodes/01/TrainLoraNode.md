> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 训练 LoRA（TrainLoraNode）

<div class="node-meta"><code>TrainLoraNode</code><span>model/training</span><span>角色：数值读取</span></div>

TrainLoraNode 使用提供的潜空间数据和条件数据，在扩散模型上创建并训练一个 LoRA（低秩适配）模型。它允许您使用自定义训练参数、优化器和损失函数对模型进行微调。该节点输出训练好的 LoRA 权重、损失历史记录图以及完成的总训练步数。

## 参数

| 参数                        | 类型                | 默认 / 范围                | 说明                                                              |
| ------------------------- | ----------------- | ---------------------- | --------------------------------------------------------------- |
| `model`                   | MODEL · 扩散模型      | —（连线输入）                | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。        |
| `latents`                 | LATENT · 潜空间      | —（连线输入）                | —                                                               |
| `positive`                | CONDITIONING · 条件 | —（连线输入）                | 你希望出现的内容，来自 CLIPTextEncode。                                     |
| `batch_size`              | INT               | 1 \~ 10000             | 一次生成的图片数量，显存占用线性增长。                                             |
| `grad_accumulation_steps` | INT               | 1 \~ 1024              | —                                                               |
| `steps`                   | INT               | 1 \~ 100000            | 去噪迭代次数。SD1.5 常用 20-30，SDXL 25-35，Flux/Qwen 20-30；过高收益递减。        |
| `learning_rate`           | FLOAT             | 1e-07 \~ 1.0，步长 1e-07  | —                                                               |
| `rank`                    | INT               | 1 \~ 128               | —                                                               |
| `optimizer`               | COMBO             | AdamW、Adam、SGD、RMSprop | —                                                               |
| `loss_function`           | COMBO             | MSE、L1、Huber、SmoothL1  | —                                                               |
| `seed`                    | INT               | ≥ 0                    | 决定初始噪声。同种子 + 同参数可完全复现；换种子换构图。上限 2^64-1。                         |
| `training_dtype`          | COMBO             | bf16、fp32、none         | —                                                               |
| `lora_dtype`              | COMBO             | bf16、fp32              | —                                                               |
| `quantized_backward`      | BOOLEAN · 布尔      | true / false           | 当使用 `训练数据类型` 为 'none' 且在量化模型上训练时，启用后可在反向传播中使用量化矩阵乘法（默认值：False）。 |
| `algorithm`               | COMBO             | LoRA、LoHa、LoKr、OFT     | —                                                               |
| `gradient_checkpointing`  | BOOLEAN · 布尔      | true / false           | —                                                               |
| `checkpoint_depth`        | INT               | 1 \~ 5                 | 梯度检查点的深度级别（默认值：1）。                                              |
| `offloading`              | BOOLEAN · 布尔      | true / false           | 训练期间将模型权重卸载到 CPU 以节省 GPU 内存（默认值：False）。                         |
| `existing_lora`           | COMBO             | \[None]                | —                                                               |
| `bucket_mode`             | BOOLEAN · 布尔      | true / false           | —                                                               |
| `bypass_mode`             | BOOLEAN · 布尔      | true / false           | 启用训练旁路模式。启用后，适配器通过前向钩子应用，而非修改权重。对于无法直接修改权重的量化模型特别有用（默认值：False）。 |

## 输出

| 输出       | 类型         | 说明         |
| -------- | ---------- | ---------- |
| lora     | LORA_MODEL | LORA_MODEL |
| loss_map | LOSS_MAP   | LOSS_MAP   |
| steps    | INT        | 整数         |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：任何 INT 参数口
- **接线**：输出的是数值，可接到任何同类型参数口（右键参数 →「转换为输入」）；常用来把图像尺寸、视频帧数动态传给下游，避免手改参数。

## 使用案例

从 `model`、`latents`、`positive` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `任何 INT 参数口`。注意：种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 端口与连线示意

![TrainLoraNode 端口与连线示意](/svg/TrainLoraNode.svg)

## 实战提示

- 种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[加载训练数据集](/nodes/01/LoadTrainingDataset.md) · [绘制损失图](/nodes/01/LossGraphNode.md) · [制作训练数据集](/nodes/01/MakeTrainingDataset.md) · [分辨率 Bucket](/nodes/01/ResolutionBucket.md) · [保存训练数据集](/nodes/01/SaveTrainingDataset.md)
