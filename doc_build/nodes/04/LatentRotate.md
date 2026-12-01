> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 旋转Latent（LatentRotate）

<div class="node-meta"><code>LatentRotate</code><span>model/latent/transform</span><span>角色：潜空间处理</span><span class="star">★ 常用节点</span></div>

LatentRotate 节点旨在按指定角度旋转图像的潜在表示。它抽象了在潜在空间中实现旋转效果的复杂性，使用户能够轻松地在生成模型的潜在空间中变换图像。

## 参数

| 参数         | 类型           | 默认 / 范围                                 | 说明                             |
| ---------- | ------------ | --------------------------------------- | ------------------------------ |
| `samples`  | LATENT · 潜空间 | —（连线输入）                                 | LATENT。采样器的输入/输出，需 VAE 解码才能看图。 |
| `rotation` | COMBO        | none、90 degrees、180 degrees、270 degrees | 顺时针为正，单位度。                     |

## 输出

| 输出  | 类型     | 说明  |
| --- | ------ | --- |
| 潜空间 | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `samples`、`rotation`（none、90 degrees、180 degrees、270 degrees） 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LatentRotate 端口与连线示意](/svg/LatentRotate.svg)

## 同类节点

[裁剪Latent](/nodes/04/LatentCrop.md) · [翻转Latent](/nodes/04/LatentFlip.md)
