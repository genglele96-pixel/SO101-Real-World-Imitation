# SO-101 Real-World Imitation Learning

[简体中文](README.zh-CN.md) · [Original project](https://github.com/Turbo176/SO101-Imitation-Learning)

Physical SO-101 pick-and-place using leader–follower demonstrations and two RGB cameras. The task is to pick up a green medicine box and place it in the black target area. The team used the collected demonstrations to train ACT and SmolVLA to **50,000 steps each**.

[@genglele96-pixel](https://github.com/genglele96-pixel) contributed to collecting the real-robot demonstrations. The dataset totals and model results below describe the **team experiment**. [Project history and credits](docs/so101/provenance.md)

## Real-robot demonstrations

<p align="center">
  <a href="media/so101/teleoperation-episode54.mp4?raw=true"><img src="media/so101/teleoperation-episode54.gif" width="800" alt="Fixed and wrist views of a human-teleoperated SO-101 picking and placing a green medicine box"></a>
</p>

**Episode 54** is a 12.23-second, original-speed teleoperation recording. Click the preview to open the MP4. [Collection and calibration guide](docs/so101/setup.md)

| Dataset | Recorded configuration |
| --- | --- |
| Hardware | SO-101 leader and follower |
| Observations | Fixed and wrist RGB at 640×480 and 30 FPS, with six joint positions |
| Actions | Six commanded joint positions |
| Demonstrations | 55 episodes, 20,512 control frames, 110 camera videos |
| Storage and split | LeRobot v2.1 with Parquet and per-camera MP4. All 55 episodes were in the training split. |

The repository includes dataset metadata, audit results and selected videos. The complete dataset and trained weights were kept outside Git. [Dataset metadata](results/so101/dataset/info.json) · [Dataset audit](results/so101/dataset/audit.json)

## Training and deployment

ACT and SmolVLA used the same demonstration dataset. ACT predicts 100-step action chunks, and SmolVLA uses images, joint state and the task instruction to predict 50-step chunks. The repository includes the saved training configurations, training logs, model checks and recording tools. [Training guide](docs/so101/training.md) · [Deployment guide](docs/so101/deployment.md)

| Checkpoint | nMAE ↓ | nRMSE ↓ | Mean joint R² ↑ |
| --- | ---: | ---: | ---: |
| ACT, 50k | 0.07877 | 0.13021 | 0.97642 |
| SmolVLA, 50k | 0.06887 | 0.12566 | 0.97702 |

The offline diagnostic compares the first 50 predicted actions with recorded targets at **15 observations from five training episodes**. nMAE and nRMSE use the per-joint training-action standard deviation. The robot recordings document selected physical runs. The aggregate physical success rate remains unreported because the complete attempt log is unavailable. [Evaluation protocol and limitations](docs/so101/evaluation.md) · [Metrics CSV](results/so101/checkpoint_metrics.csv)

[![Four frames from the physical SO-101 pick-and-place recording](media/so101/task-sequence.webp)](media/so101/deployment-trial06-telemetry.mp4?raw=true)

**Trial 06** shows the fixed view, the saved wrist view and six-joint telemetry over 18.77 seconds. Upstream labels the run SmolVLA based on maintainer confirmation. The wrist recording ends at 14.20 seconds, and the video marks the missing interval. The telemetry plots measured joint positions and the position targets sent to the servos. [Trial 06 MP4](media/so101/deployment-trial06-telemetry.mp4?raw=true) · [Trial 03 failure recording](media/so101/deployment-trial03-two-view.mp4?raw=true) · [Trial inventory](results/so101/physical_trials.csv)

## Reproduce the offline metrics

The saved prediction arrays allow the published diagnostic metrics to be recomputed on a CPU. Run these commands from the repository root with Python 3.10 or a newer supported version.

```bash
python -m pip install numpy
python scripts/so101/verify_results.py
```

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
