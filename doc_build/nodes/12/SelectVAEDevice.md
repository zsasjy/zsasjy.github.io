> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 选择VAE设备（SelectVAEDevice）

<div class="node-meta"><code>SelectVAEDevice</code><span>advanced/multigpu</span><span>角色：VAE 加载</span></div>

此节点允许您手动选择 VAE 模型应放置的 GPU 设备。默认情况下，VAE 会放置在模型加载器分配的设备上，但您可以将其固定到特定的 GPU（例如 `gpu:0`、`gpu:1`）。如果所选设备在您的机器上不可用，该节点将直接传递 VAE 而不做任何更改，并记录一条消息，而不是导致失败。

## 参数

| 参数       | 类型         | 默认 / 范围 | 说明                                                   |
| -------- | ---------- | ------- | ---------------------------------------------------- |
| `vae`    | VAE · 自编码器 | —（连线输入） | 现在已分配到所选设备的 VAE 模型。如果请求的设备不可用或无效，则 VAE 会直接传递而不做任何更改。 |
| `device` | COMBO      | default | —                                                    |

## 输出

| 输出  | 类型  | 说明   |
| --- | --- | ---- |
| VAE | VAE | 自编码器 |

## 怎么接

- **上游**：VAELoader / CheckpointLoaderSimple
- **下游**：VAEDecode / VAEEncode
- **接线**：输出 VAE 接 VAEDecode 的 `vae` 或 VAEEncode 的 `vae`；换 VAE 是最快的画质微调手段。

## 使用案例

属于「VAE 加载」类节点，向下游提供编码 / 解码器。从 `vae`、`device`（default） 开始填就能跑起来。典型接法：`VAELoader` → 本节点 → `VAEDecode`。输出类型是 VAE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SelectVAEDevice 端口与连线示意](/svg/SelectVAEDevice.svg)

## 同类节点

[多GPU CFG 拆分](/nodes/12/MultiGPU_WorkUnits.md) · [选择 CLIP 设备](/nodes/12/SelectCLIPDevice.md) · [选择模型设备](/nodes/12/SelectModelDevice.md)
