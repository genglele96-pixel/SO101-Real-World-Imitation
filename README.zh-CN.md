# SO-101 真机模仿学习

[English](README.md) · [原项目](https://github.com/Turbo176/SO101-Imitation-Learning)

使用 SO-101 主从臂和固定、腕部两路 RGB 相机采集遥操作示教。任务是夹起绿色药盒并放入黑色目标区。团队使用这批数据对 ACT 和 SmolVLA 各训练 **50,000 步**，并保存了训练日志、离线诊断和部分真机录像。

**我的贡献**　[@genglele96-pixel](https://github.com/genglele96-pixel) 作为项目协作者，参与了 SO-101 真机示教数据采集。下文的数据规模和模型结果属于团队实验。[实验记录与署名](docs/so101/provenance.md)

## 双视角真机示教

<p align="center">
  <a href="media/so101/teleoperation-episode54.mp4?raw=true"><img src="media/so101/teleoperation-episode54.gif" width="800" alt="固定与腕部相机记录的 SO-101 人工遥操作抓放示教"></a>
</p>

**Episode 54** 是一段 12.23 秒的原速遥操作录像。点击动图可打开 MP4。[设备配置与采集流程](docs/so101/setup.md)

| 项目 | 公开记录 |
| --- | --- |
| 设备 | SO-101 主动臂与从动臂 |
| 观测 | 固定和腕部 RGB，640×480、30 FPS，记录六路实测位置 |
| 动作 | 六路位置指令，包含夹爪 |
| 数据规模 | 55 个示教回合、20,512 个控制帧、110 段相机视频 |
| 格式与划分 | LeRobot v2.1，每回合保存 Parquet 和双路 MP4，55 个回合均用于训练 |

公开版提供数据元信息、审计记录和选录视频。完整原始数据与训练权重在 Git 仓库之外保存。[数据元信息](results/so101/dataset/info.json) · [数据审计](results/so101/dataset/audit.json)

## 训练与真机部署记录

ACT 使用 100 步动作块，SmolVLA 接收图像、关节状态与任务指令，使用 50 步动作块。两条训练配置均使用这批示教数据，仓库提供参数、日志和部署工具。[训练指南](docs/so101/training.md) · [部署指南](docs/so101/deployment.md)

| 50k 检查点 | 归一化 MAE ↓ | 归一化 RMSE ↓ | 各关节平均 R² ↑ |
| --- | ---: | ---: | ---: |
| ACT | 0.07877 | 0.13021 | 0.97642 |
| SmolVLA | 0.06887 | 0.12566 | 0.97702 |

离线诊断从 5 个训练回合中取 **15 个观测点**，将预测的前 50 步动作和示教目标比较。归一化误差按各关节在训练数据中的动作标准差计算。指标反映训练样本上的动作拟合。真机留存的是选录回合，缺少完整尝试清单，因此真机汇总成功率留空。[诊断方法与试验记录](docs/so101/evaluation.md) · [指标 CSV](results/so101/checkpoint_metrics.csv)

[![SO-101 真机接近、抬升、下放和松夹画面](media/so101/task-sequence.webp)](media/so101/deployment-trial06-telemetry.mp4?raw=true)

**Trial 06** 的固定视角保留 18.77 秒，腕部录像在 14.20 秒结束，视频对后段缺失区间做了标注。曲线记录六路实测位置和发送目标。原项目依据维护者确认将该录像标为 SmolVLA。[Trial 06 真机视频](media/so101/deployment-trial06-telemetry.mp4?raw=true) · [Trial 03 未完成放置](media/so101/deployment-trial03-two-view.mp4?raw=true) · [真机录像清单](results/so101/physical_trials.csv)

## 复算指标与复现实验

在仓库根目录用 Python 和 NumPy 复算公开的离线诊断。脚本读取已保存的模型预测和目标动作。

```bash
python -m pip install numpy
python scripts/so101/verify_results.py
```

| 指南 | 内容 |
| --- | --- |
| [设备与示教](docs/so101/setup.md) | 配置串口、相机、标定和录制参数，采集自己的兼容数据 |
| [训练](docs/so101/training.md) | 配置 ACT 或 SmolVLA，运行训练并管理检查点 |
| [部署](docs/so101/deployment.md) | 准备匹配的检查点和预处理资源，核对相机映射、关节顺序及归一化 |
| [评测](docs/so101/evaluation.md) | 复查离线预测、录像时序、关节位置曲线与试验记录 |

## 来源与许可

此作品集说明基于 Turbo176 发布的公开协作项目整理。实验实现和记录的来源见项目历史。学习框架基于 Hugging Face LeRobot，策略沿用上游 ACT 和 SmolVLA。[公开源版本](https://github.com/Turbo176/SO101-Imitation-Learning/tree/f43a91230e5fa4ccd5594f1d08d099e08a7c0afc) · [项目历史与署名](docs/so101/provenance.md)

代码按 [Apache-2.0](LICENSE) 发布，版权与署名见 [NOTICE](NOTICE)。模型资产沿用各自的上游许可。
