> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 06 遮罩与合成

遮罩是局部重绘与图层合成的坐标系：白色生效、黑色忽略。90% 的「重绘后边缘有硬块」问题，都能靠 GrowMask + FeatherMask 解决；90% 的「改了不该改的地方」问题，都是遮罩反了或者通道选错。

## 关联工作流

### 局部重绘（Inpaint）

![局部重绘（Inpaint）](/svg/wf-inpaint.svg)

<p class="figcap">遮罩决定改哪里：LoadImageMask 取 alpha 通道，GrowMask 外扩、FeatherMask 羽化。编码用 VAEEncodeForInpaint 能让接缝更自然，降噪 0.6-0.9 之间按改动幅度调。</p>

## 本章节点分布

| 分类                  | 中文名     | 节点数 |
| ------------------- | ------- | --- |
| `image/mask`        | 图像 · 遮罩 | 13  |
| `image/compositing` | 图像 · 合成 | 4   |

## 节点清单

### 图像 · 遮罩

<span class="catpath">`image/mask` · 13 个</span>

| 节点                                                                                                    | 角色    | 参数 | 输出    |
| ----------------------------------------------------------------------------------------------------- | ----- | -- | ----- |
| [批量mask](/nodes/06/BatchMasksNode.md)<br/><code>BatchMasksNode</code>                                 | 遮罩处理  | 1  | MASK  |
| [裁剪遮罩](/nodes/06/CropMask.md) ★<br/><code>CropMask</code>                                             | 遮罩处理  | 5  | MASK  |
| [羽化遮罩](/nodes/06/FeatherMask.md) ★<br/><code>FeatherMask</code>                                       | 遮罩处理  | 5  | MASK  |
| [扩展遮罩](/nodes/06/GrowMask.md) ★<br/><code>GrowMask</code>                                             | 遮罩处理  | 3  | MASK  |
| [图像颜色到遮罩](/nodes/06/ImageColorToMask.md) ★<br/><code>ImageColorToMask</code>                          | 遮罩处理  | 2  | MASK  |
| [图像转换为遮罩](/nodes/06/ImageToMask.md) ★<br/><code>ImageToMask</code>                                    | 遮罩处理  | 2  | MASK  |
| [反转遮罩](/nodes/06/InvertMask.md) ★<br/><code>InvertMask</code>                                         | 遮罩处理  | 1  | MASK  |
| [合成遮罩](/nodes/06/MaskComposite.md) ★<br/><code>MaskComposite</code>                                   | 遮罩处理  | 5  | MASK  |
| [预览遮罩](/nodes/06/MaskPreview.md) ★<br/><code>MaskPreview</code>                                       | 输出落盘  | 1  | MASK  |
| [遮罩转换为图像](/nodes/06/MaskToImage.md) ★<br/><code>MaskToImage</code>                                    | 遮罩转图像 | 1  | IMAGE |
| [纯块遮罩](/nodes/06/SolidMask.md) ★<br/><code>SolidMask</code>                                           | 遮罩处理  | 3  | MASK  |
| [遮罩阈值](/nodes/06/ThresholdMask.md) ★<br/><code>ThresholdMask</code>                                   | 遮罩处理  | 2  | MASK  |
| [VOIDQuadmaskPreprocess](/nodes/06/VOIDQuadmaskPreprocess.md)<br/><code>VOIDQuadmaskPreprocess</code> | 遮罩处理  | 2  | MASK  |

### 图像 · 合成

<span class="catpath">`image/compositing` · 4 个</span>

| 节点                                                                                                 | 角色   | 参数 | 输出           |
| -------------------------------------------------------------------------------------------------- | ---- | -- | ------------ |
| [合成图像（遮罩）](/nodes/06/ImageCompositeMasked.md) ★<br/><code>ImageCompositeMasked</code>              | 图像处理 | 6  | IMAGE        |
| [合并图像Alpha](/nodes/06/JoinImageWithAlpha.md)<br/><code>JoinImageWithAlpha</code>                   | 图像处理 | 2  | IMAGE        |
| [Porter-Duff图像合成](/nodes/06/PorterDuffImageComposite.md)<br/><code>PorterDuffImageComposite</code> | 图像处理 | 5  | IMAGE / MASK |
| [分离图像Alpha](/nodes/06/SplitImageWithAlpha.md)<br/><code>SplitImageWithAlpha</code>                 | 图像处理 | 1  | IMAGE / MASK |
