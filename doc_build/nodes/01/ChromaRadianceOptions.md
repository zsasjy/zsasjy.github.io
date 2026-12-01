> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# ChromaRadiance选项（ChromaRadianceOptions）

<div class="node-meta"><code>ChromaRadianceOptions</code><span>model/patch/chroma radiance</span><span>角色：模型补丁</span></div>

ChromaRadianceOptions 节点允许你为 Chroma Radiance 模型配置高级设置。它会将包装器附加到现有模型，并且仅在当前 sigma 值落在配置范围内时，在去噪过程中应用所选选项，从而控制 NeRF 瓦片大小和文本 token ID 处理。

## 参数

| 参数                         | 类型           | 默认 / 范围      | 说明                                          |
| -------------------------- | ------------ | ------------ | ------------------------------------------- |
| `model`                    | MODEL · 扩散模型 | —（连线输入）      | 应用了 Chroma Radiance 选项的模型；如果没有选项生效，则为未更改的模型 |
| `preserve_wrapper`         | BOOLEAN · 布尔 | true / false | —                                           |
| `start_sigma`              | FLOAT        | 0.0 \~ 1.0   | 区间起始，可为负。                                   |
| `end_sigma`                | FLOAT        | 0.0 \~ 1.0   | 区间结束，不含。                                    |
| `nerf_tile_size`           | INT          | ≥ -1         | —                                           |
| `force_sequential_txt_ids` | BOOLEAN · 布尔 | true / false | —                                           |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`preserve_wrapper`（True）、`start_sigma`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![ChromaRadianceOptions 端口与连线示意](/svg/ChromaRadianceOptions.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。
