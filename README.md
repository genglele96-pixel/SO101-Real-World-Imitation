# SO-101 Real-World Imitation Learning

[简体中文](README.zh-CN.md) · [Original project](https://github.com/Turbo176/SO101-Imitation-Learning)

A physical SO-101 picks up a green medicine box and places it in a marked area. I helped collect the leader–follower demonstrations for this team experiment as [@genglele96-pixel](https://github.com/genglele96-pixel). The team trained ACT and SmolVLA on the same data for **50,000 steps each**. [Project history and credits](docs/so101/provenance.md)

## Data collection

1. Calibrate the SO-101 leader and follower and check that the follower tracks the leader. The operator moves the leader arm by hand to pick up the green box and place it in the target area.
2. Record the workspace with a fixed RGB camera and the gripper with a wrist RGB camera. For each control step, LeRobot stores both views on the dataset timeline, the six measured positions and the six position commands sent to the follower, including the gripper.
3. Save each episode's state and actions in Parquet and its camera streams as separate MP4s. The audit checks frame counts, timestamps and readable camera videos. [Recording procedure](docs/so101/setup.md#data-collection) · [Teleoperation example, Episode 54](media/so101/showcase/teleoperation-episode54.mp4?raw=true)

| Dataset | Recorded configuration |
| --- | --- |
| Hardware | SO-101 leader and follower |
| Observations | Fixed and wrist RGB at 640×480 and 30 FPS, with six joint positions |
| Actions | Six commanded joint positions |
| Demonstrations | **55 episodes**, **20,512 control frames**, **110 camera videos** |
| Recorded duration | 11.40 min in total, 9.30–13.37 s per episode |
| Format and split | LeRobot v2.1. All 55 episodes were used for training. |

The repository includes dataset metadata, audit results and selected videos. The complete dataset and trained weights were kept outside Git. [Dataset metadata](results/so101/dataset/info.json) · [Dataset audit](results/so101/dataset/audit.json)

## Real-robot test videos

Both recordings are from deployments attributed to SmolVLA by the original project's maintainer. They show selected runs. The aggregate physical success rate remains unreported. [Trial inventory](results/so101/physical_trials.csv)

### Trial 06 · Grasp and place

https://github.com/user-attachments/assets/dce42eb0-fde5-4dd7-9171-9e3d30ed2ca4

The fixed camera shows the arm picking up the box and placing it in the target area over 18.77 seconds. [Original MP4](media/so101/deployment-trial06.mp4?raw=true) · [Joint telemetry](media/so101/deployment-trial06-telemetry.mp4?raw=true)

### Trial 03 · Box tips before placement

https://github.com/user-attachments/assets/894159d8-e838-43f9-b7b2-b1e4407f14c0

The box tips during the grasp attempt and stays outside the target area. A hand enters near the end of the 12.23-second recording. [Two-view MP4](media/so101/showcase/deployment-trial03.mp4?raw=true)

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
