> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 局部重绘 · 遮罩

只改图里框住的那块，其余像素原样保留。换衣服、换表情、去掉画面里的杂物，都靠这套。

<div class="fig-scroll">

![局部重绘工作流](/svg/case-inpaint.svg)

</div>

## 链路拆解

```
LoadImage ─ IMAGE ─┬─→ VAEEncodeForInpaint.pixels ─ LATENT ─→ KSampler.latent_image
          └ MASK ──┴─→ VAEEncodeForInpaint.mask
```

和普通图生图相比，多了一条 MASK 线，编码节点换成 [VAEEncodeForInpaint](/nodes/04/VAEEncodeForInpaint.md)。这个节点会把遮罩区域涂成中性灰再编码，让模型知道「这里是要重画的地方」，而不是把它当成图像内容。

## 遮罩从哪来

三种来源，按场景选：

| 来源            | 怎么做                                          | 适用         |
| ------------- | -------------------------------------------- | ---------- |
| 图片自带 alpha 通道 | PNG / WebP 带透明区域，`LoadImage` 的 MASK 输出直接可用   | 素材本身就是抠好的  |
| 画布上手动涂        | 右键 `LoadImage` → Open in MaskEditor，刷子涂要改的区域 | 最常用，几分钟搞定  |
| 外部二值图         | 白色是要改、黑色是保留，用 `LoadImage` 载入后接 `ImageToMask` | 批量处理、有现成遮罩 |

MaskEditor 的用法：进去后调笔刷大小，涂完点保存，遮罩会跟着 `LoadImage` 一起存下来，不用另外接节点。

## 参数

**VAEEncodeForInpaint**

| 参数             | 推荐      | 说明                        |
| -------------- | ------- | ------------------------- |
| `grow_mask_by` | 6 \~ 12 | 把遮罩向外扩几像素，避免接缝。边缘有明显痕迹就加大 |

**KSampler**

| 参数        | 推荐                            | 说明            |
| --------- | ----------------------------- | ------------- |
| `denoise` | 1.0（专用 inpaint 模型）或 0.8（普通模型） | 局部重绘不需要保留噪声信息 |
| `steps`   | 25                            | —             |
| `cfg`     | 7                             | —             |

用普通底模做 inpaint 时，`denoise` 给 0.75 \~ 0.85 效果更自然，因为它没有专门的 inpaint 训练，满值容易在接缝处出现色块。

## 提示词

只描述**框住的那块**要变成什么，不要描述整张图：

```
wearing a red wool coat, standing pose
```

反向照常写通用负面词即可。如果重绘区域是脸，正向里把五官、光影再描述一遍，一致性会更好。

## 常见坑

**整个画面都被重画了** —— 遮罩是空的或全白。回去看 MaskEditor 有没有真的涂上，遮罩缩略图里应该是黑底白色区域。

**重绘边缘有硬接缝** —— `grow_mask_by` 给小了，调到 12；还不行就降低 `denoise` 到 0.85。

**重绘区域颜色和周围不搭** —— 提示词里补上光线描述（`warm indoor lighting`），模型会跟着周围环境走。

**接不上 MASK 端口** —— 只有 `LoadImage` 这一类节点带 MASK 输出，普通 `Image` 类型接不进去，中间要过 `ImageToMask` 转一次。

## 变体

- **VAEEncode + SetLatentNoiseMask**：另一种常见写法，先用普通 `VAEEncode` 编码，再用 [SetLatentNoiseMask](/nodes/04/SetLatentNoiseMask.md) 指定噪声区域。和 `VAEEncodeForInpaint` 效果接近，区别是它不会把遮罩区涂灰，更适合 `denoise` 较低的修补。
- **扩图**：遮罩画在图外扩一圈，配合 `Pad Image for Outpainting` 使用，属于同一个思路的延伸。
- **批量换脸**：遮罩固定，图批量换，把 `LoadImage` 的路径做成批量循环即可。
