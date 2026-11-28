# SO-101 真机模仿学习

[English](README.md) · [原项目](https://github.com/Turbo176/SO101-Imitation-Learning)

用 SO-101 夹起绿色药盒，再放进黑色目标区。我参与了主从臂的真机示教采集（[@genglele96-pixel](https://github.com/genglele96-pixel)）。团队用同一批数据训练 ACT 和 SmolVLA，各运行 **50,000 步**。[实验记录与署名](docs/so101/provenance.md)

## 真机抓放

<p align="center">
  <a href="media/so101/deployment-trial06.mp4?raw=true"><img src="media/so101/showcase/deployment-trial06.jpg" width="640" alt="真实 SO-101 在黑色目标区上方夹持绿色药盒"></a>
</p>

点击图片可看完整的 18.77 秒固定相机原片。Trial 06 记录机械臂接近、夹起和放下药盒，原项目依据维护者确认将该回合标为 SmolVLA。留存的是选录回合，真机汇总成功率留空。[固定相机 MP4](media/so101/deployment-trial06.mp4?raw=true) · [关节记录](media/so101/deployment-trial06-telemetry.mp4?raw=true) · [试验清单](results/so101/physical_trials.csv)

## 示教采集

固定相机拍摄整个工作区，腕部相机跟随夹爪。Episode 54 保留两路完整画面和原速的 12.23 秒遥操作过程。[双视角示教 MP4](media/so101/showcase/teleoperation-episode54.mp4?raw=true) · [采集流程](docs/so101/setup.md)

| 项目 | 公开记录 |
| --- | --- |
| 设备 | SO-101 主动臂与从动臂 |
| 观测 | 固定和腕部 RGB，640×480、30 FPS，记录六路实测位置 |
| 动作 | 六路位置指令，包含夹爪 |
| 数据规模 | 55 个示教回合、20,512 个控制帧、110 段相机视频 |
| 格式与划分 | LeRobot v2.1，每回合保存 Parquet 和双路 MP4，55 个回合均用于训练 |

公开版提供数据元信息、审计记录和选录视频。完整原始数据与训练权重在 Git 仓库之外保存。[数据元信息](results/so101/dataset/info.json) · [数据审计](results/so101/dataset/audit.json)

## 训练方法与结果

| 策略 | 参数更新方式 | 训练目标 |
| --- | --- | --- |
| ACT | 用 ImageNet 权重初始化 ResNet-18，视觉骨干和 ACT 策略网络一起训练 | 动作重建 L1 + 10 × KL |
| SmolVLA | 冻结视觉语言主干，更新动作专家、状态与动作投影和动作时间 MLP | 流匹配 MSE |

两组均由优化器直接更新可训练权重，归档配置没有 LoRA 适配器。SmolVLA 历史运行的初始权重来源缺少启动记录，文档分别列出归档配置和可执行的新训练配方。[参数配置与源码](docs/so101/training.md#parameter-updates)

![ACT 与 SmolVLA 的训练损失，各自使用独立纵轴](media/so101/paper/training-loss.png)

**训练损失。** 两个面板各用独立的对数纵轴，展示各自训练目标的变化。[下载矢量 PDF](media/so101/paper/training-loss.pdf)

![两个策略在相同示教观测上的检查点动作误差](media/so101/paper/checkpoint-action-fit.png)

**检查点动作误差。** 两个策略使用同一组观测和示教目标比较未来 50 步预测。样本来自 5 个训练回合，共 15 个观测点。50k 时，ACT 和 SmolVLA 的归一化 MAE 分别为 0.07877 和 0.06887。[下载矢量 PDF](media/so101/paper/checkpoint-action-fit.pdf) · [指标 CSV](results/so101/checkpoint_metrics.csv) · [诊断方法](docs/so101/evaluation.md#diagnostic-method)

## 复算指标与复现实验

在仓库根目录用 Python 和 NumPy 复算公开的离线诊断。脚本读取已保存的模型预测和目标动作。

```bash
python -m pip install numpy
python scripts/so101/verify_results.py
```

安装 Matplotlib 后运行 `python scripts/so101/plot_paper_results.py` 可以重绘两张训练图。[绘图数据与参考](docs/so101/evaluation.md#paper-style-figures)

| 指南 | 内容 |
| --- | --- |
| [设备与示教](docs/so101/setup.md) | 配置串口、相机、标定和录制参数，采集自己的兼容数据 |
| [训练](docs/so101/training.md) | 配置 ACT 或 SmolVLA，运行训练并管理检查点 |
| [部署](docs/so101/deployment.md) | 准备匹配的检查点和预处理资源，核对相机映射、关节顺序及归一化 |
| [评测](docs/so101/evaluation.md) | 复查离线预测、录像时序、关节位置曲线与试验记录 |

## 来源与许可

此作品集说明基于 Turbo176 发布的公开协作项目整理。实验实现和记录的来源见项目历史。学习框架基于 Hugging Face LeRobot，策略沿用上游 ACT 和 SmolVLA。[公开源版本](https://github.com/Turbo176/SO101-Imitation-Learning/tree/f43a91230e5fa4ccd5594f1d08d099e08a7c0afc) · [项目历史与署名](docs/so101/provenance.md)

代码按 [Apache-2.0](LICENSE) 发布，版权与署名见 [NOTICE](NOTICE)。模型资产沿用各自的上游许可。
