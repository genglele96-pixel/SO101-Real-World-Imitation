# SO-101 Real-World Imitation Learning

[简体中文](README.zh-CN.md) · [Original project](https://github.com/Turbo176/SO101-Imitation-Learning)

A physical SO-101 picks up a green medicine box and places it in a marked area. I helped collect the leader–follower demonstrations for this team experiment as [@genglele96-pixel](https://github.com/genglele96-pixel). The team trained ACT and SmolVLA on the same data for **50,000 steps each**. [Project history and credits](docs/so101/provenance.md)

## Real-robot pick-and-place

<p align="center">
  <a href="media/so101/deployment-trial06.mp4?raw=true"><img src="media/so101/showcase/deployment-trial06.jpg" width="640" alt="A physical SO-101 holding the green box above the black target area"></a>
</p>

Trial 06 shows the approach, lift and placement in 18.77 seconds. Upstream attributes the run to SmolVLA based on maintainer confirmation. The available records cover selected trials, and the aggregate physical success rate remains unreported. [Fixed-camera MP4](media/so101/deployment-trial06.mp4?raw=true) · [Joint telemetry](media/so101/deployment-trial06-telemetry.mp4?raw=true) · [Trial inventory](results/so101/physical_trials.csv)

## Demonstration data

During collection, the fixed camera covers the workspace and the wrist camera follows the gripper. Both views of the 12.23-second Episode 54 are available at their original speed. [Two-view teleoperation MP4](media/so101/showcase/teleoperation-episode54.mp4?raw=true) · [Collection and calibration](docs/so101/setup.md)

| Dataset | Recorded configuration |
| --- | --- |
| Hardware | SO-101 leader and follower |
| Observations | Fixed and wrist RGB at 640×480 and 30 FPS, with six joint positions |
| Actions | Six commanded joint positions |
| Demonstrations | 55 episodes, 20,512 control frames, 110 camera videos |
| Storage and split | LeRobot v2.1 with Parquet and per-camera MP4. All 55 episodes were in the training split. |

The repository includes dataset metadata, audit results and selected videos. The complete dataset and trained weights were kept outside Git. [Dataset metadata](results/so101/dataset/info.json) · [Dataset audit](results/so101/dataset/audit.json)

## Training

| Policy | Parameter updates | Objective |
| --- | --- | --- |
| ACT | Joint training of the ImageNet-initialized ResNet-18 and ACT policy network | L1 action reconstruction + 10 × KL |
| SmolVLA | Frozen vision-language backbone. The action expert, state and action projections, and action-time MLP are trained. | Flow-matching MSE |

Both optimizers update trainable weights directly. The saved configurations use zero LoRA adapters. The initial weight source for the historical SmolVLA run is unconfirmed. [Configs and implementation](docs/so101/training.md#parameter-updates)

![Separate ACT and SmolVLA training loss curves from the released logs](media/so101/paper/training-loss.png)

**Training loss.** Each panel uses its policy's own objective and logarithmic vertical scale. [Vector PDF](media/so101/paper/training-loss.pdf)

![ACT and SmolVLA checkpoint action errors on the same recorded observations](media/so101/paper/checkpoint-action-fit.png)

**Checkpoint action fit.** Both policies are compared with the recorded 50-step targets at the same 15 observations from five training episodes. At 50k steps ACT and SmolVLA have nMAE of 0.07877 and 0.06887, respectively. [Vector PDF](media/so101/paper/checkpoint-action-fit.pdf) · [Metrics CSV](results/so101/checkpoint_metrics.csv) · [Method](docs/so101/evaluation.md#diagnostic-method)

## Reproduce the offline metrics

The saved prediction arrays allow the published diagnostic metrics to be recomputed on a CPU. Run these commands from the repository root with Python 3.10 or a newer supported version.

```bash
python -m pip install numpy
python scripts/so101/verify_results.py
```

For the two paper-style figures, install Matplotlib and run `python scripts/so101/plot_paper_results.py`. [Figure sources](docs/so101/evaluation.md#paper-style-figures)

To collect new data, train a policy and run it on hardware, follow the guides below. Training requires the corresponding dataset, and deployment requires a compatible checkpoint and its processor assets.

| Guide | Contents |
| --- | --- |
| [Setup and data collection](docs/so101/setup.md) | Environment, camera assignment, calibration, recording and replay |
| [Training](docs/so101/training.md) | ACT and SmolVLA configurations, remote GPU workflow and checkpoints |
| [Deployment](docs/so101/deployment.md) | Input and action conventions, local model checks and real-robot recording |
| [Evaluation](docs/so101/evaluation.md) | Offline action errors, video timing, joint traces and trial records |

## Attribution and license

This portfolio fork is based on the public [SO101-Imitation-Learning project](https://github.com/Turbo176/SO101-Imitation-Learning/tree/f43a91230e5fa4ccd5594f1d08d099e08a7c0afc). The original implementation, records and credits come from the collaborative project. The learning stack builds on Hugging Face LeRobot, ACT and SmolVLA. [Attribution and project history](docs/so101/provenance.md)

The source code is available under [Apache-2.0](LICENSE). See [NOTICE](NOTICE) for upstream copyright and attribution. Model assets remain subject to their upstream terms.
