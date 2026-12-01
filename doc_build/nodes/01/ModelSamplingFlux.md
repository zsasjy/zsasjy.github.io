> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 采样算法（Flux）（ModelSamplingFlux）

<div class="node-meta"><code>ModelSamplingFlux</code><span>model/patch/flux</span><span>角色：模型补丁</span><span class="star">★ 常用节点</span></div>

ModelSamplingFlux 节点根据图像尺寸计算移位参数，对给定模型应用 Flux 模型采样。它会创建一种专门的采样配置，根据指定的宽度、高度和移位参数调整模型的行为，然后返回已应用新采样设置的修改后模型。

## 参数

| 参数           | 类型           | 默认 / 范围              | 说明                                           |
| ------------ | ------------ | -------------------- | -------------------------------------------- |
| `model`      | MODEL · 扩散模型 | —（连线输入）              | 应用了 Flux 采样配置的修改后模型                          |
| `max_shift`  | FLOAT        | 0.0 \~ 100.0，步长 0.01 | Flow 类模型（Flux 等）的采样偏移，分辨率越高越需要调大。            |
| `base_shift` | FLOAT        | 0.0 \~ 100.0，步长 0.01 | Flow 匹配模型的时间步偏移基准，通常保持默认。                    |
| `width`      | INT          | 16 \~ 16384，步长 8     | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`     | INT          | 16 \~ 16384，步长 8     | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`max_shift`（1.15）、`base_shift`（0.5） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![ModelSamplingFlux 端口与连线示意](/svg/ModelSamplingFlux.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 同类节点

[USO风格参考](/nodes/01/USOStyleReference.md)
