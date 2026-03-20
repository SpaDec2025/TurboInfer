# Artifact Appendix

Welcome to the official repository for our paper. This project contains the source code, raw experimental data, Android applications (APKs), pre-compiled model weights, and automation scripts required to reproduce our experimental results.

---

## 📂 1. Source Code & Scripts

The `code/` directory contains the core implementation and data management tools:

*   **[`ztt_source_code/`](./code/ztt_source_code/)**: Core implementation of the Ztt algorithm. Originally a SOTA method, we have extended its compatibility to Large Language Models (LLMs) and utilized it as a competitive baseline.
*   **[`data_fetch/`](./code/data_fetch/)**: Data Retrieval Scripts.During on-device inference, profiling data (such as execution logs, timestamps, and hardware metrics) is saved to the smartphone's internal storage. These scripts automate the process of pulling that data from the mobile device to the host PC for post-processing and analysis.
*   **[`plotting_scripts/`](./code/plotting_scripts/)**: Python scripts used to process the raw experimental data (from the `data/` directory) and generate the charts and figures presented in the paper.To run the plotting scripts and ensure consistent visualization results, we recommend setting up a Python environment (Conda or venv). A `requirements.txt` file is provided .

**Option A: Using Pip (Recommended for venv)**
```bash
# 1. Navigate to the plotting directory
cd code/plotting_scripts/

# 2. Install dependencies
pip install -r requirements.txt

---

## 📂 2. Raw Experimental Data

The **[`data/`](./data/)** directory contains the raw data of the experimental results presented in our paper. You can use the Python scripts provided in the [`code/plotting_scripts/`](./code/plotting_scripts/) directory to directly process this raw data and reproduce the plots and figures.

---

## 📱 3. Android Applications (APKs)

We provide two versions of the APK for evaluation. Both versions are built on the **MLC-LLM** framework and have our proposed methods fully integrated.

| APK Version | Compatibility Note |
| :--- | :--- |
| **[With PMU](./apks/withPMU.zip)** | Includes logic for accessing the GPU Performance Monitoring Unit (PMU). |
| **[No PMU](./apks/NoPMU.zip)** | Standard version without PMU access logic. |

### Why provide two versions?
The functionality and the core algorithms are identical in both versions. The reason for providing two separate APKs is strictly to ensure **hardware compatibility**:
*   **PMU Access Restrictions:** Accessing low-level hardware counters (PMU) requires specific kernel permissions and hardware driver support. 
*   **Device Failures:** On some commercial smartphones, these hardware-level counters are locked by manufacturers or restricted by security policies. On such devices, an APK that attempts to initialize PMU access may fail to launch or crash during runtime.
*   **Solution:** If the "With PMU" version does not run on your specific device, please use the "No PMU" version to evaluate the inference performance.

### 🛡️ Hardware Support for PMU
PMU access is better supported on devices that allow hardware-level profiling. For a comprehensive list of devices that officially support GPU counters, please refer to the [Android GPU Inspector (AGI) Supported Devices](https://developer.android.com/agi/supported-devices).

The following table summarizes common devices with known hardware-level support for GPU monitoring:

| Device Name | GPU Model |
| :--- | :--- |
| **Google Pixel 4 / 4 XL** | Qualcomm® Adreno™ 640 |
| **Google Pixel 4a** | Qualcomm® Adreno™ 618 |
| **Google Pixel 4a 5G / Pixel 5** | Qualcomm® Adreno™ 620 |
| **Google Pixel 6 / 6 Pro / 6a** | Arm® Mali™ G78 |
| **Google Pixel 7 / 7 Pro** | Arm® Mali™ G710 |
| **Samsung Galaxy S10 Series** | Qualcomm® Adreno™ 640 / Arm® Mali™ G76 |
| **Samsung Galaxy S20 Series** | Qualcomm® Adreno™ 650 / Arm® Mali™ G77 |
| **Samsung Galaxy S21 Series** | Qualcomm® Adreno™ 660 / Arm® Mali™ G78 |
| **Samsung Galaxy Note 10 Series** | Qualcomm® Adreno™ 640 / Arm® Mali™ G76 |
| **Samsung Galaxy Note 20 Series** | Qualcomm® Adreno™ 650 / Arm® Mali™ G77 |
| **OPPO Find X3 Pro** | Qualcomm® Adreno™ 660 |
| **OPPO Find X3 / Reno 6 Pro+** | Qualcomm® Adreno™ 650 |
| **OnePlus 9R** | Qualcomm® Adreno™ 650 |


---

## 🧠 4. Compiled Model Weights (Offline Deployment)

To ensure a stable and fully offline deployment, we provide pre-compiled model weights. 

Available on:

[![Hugging Face Model](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Models-yellow)](https://huggingface.co/spadec/precompiled-models) https://huggingface.co/spadec/precompiled-models

**Why Offline Deployment?**
By providing the compiled models, we avoid common issues associated with online downloads (such as network instability or server timeouts) and environment-specific compilation errors on the mobile device. These weights are ready to be pushed directly to the smartphone’s designated directory.

### Deployment Instructions
Since modern Android systems enforce strict storage policies, we recommend a two-step staging approach to push the weights to the app's sandbox. for example:
```bash
# 1. Push compiled model weights from PC to Android temporary staging directory
adb push ./Qwen1.5_1.8B_Chat_q4f32_1 /data/local/tmp/

# 2. Create the target application-specific sandbox directory
# Note: Ensure you have launched the APK once before this step
adb shell "mkdir -p /storage/emulated/0/Android/data/ai.mlc.mlcchat/files/"

# 3. Copy the weights to the target directory for offline inference
adb shell "cp -r /data/local/tmp/Qwen1.5_1.8B_Chat_q4f32_1/ /storage/emulated/0/Android/data/ai.mlc.mlcchat/files/"
```

## 📊 5. Additional Results
This section presents supplementary experimental results, focusing on the GPU stall ratios to analyze execution bottlenecks during LLM inference on mobile devices.

💡 Note: The raw experimental data is available in the ./data/ directory, and the scripts used to process it and generate the figures below are available in the ./code/plotting_scripts/ directory.

A. Kernel-Level GPU Stall Analysis
Extracted from KernelTimestamp.txt, this analysis measures the proportion of idle time between individual GPU kernel executions. It highlights scheduling inefficiencies and GPU underutilization at a fine-grained level.

![alt text](./assets/images/kernel_stall.jpeg)

Figure 1: Kernel-level GPU stall ratios during the decode phase. (Corresponds to Figure 5(a) in the submission).

B. Token-Level GPU Stall Analysis
Extracted from OpTimeline.txt, this metric evaluates the GPU idle time between the generation of consecutive tokens. It provides a broader view of sequential token generation efficiency and exposes bottlenecks caused by inter-token delays.

![alt text](./assets/images/token_stall.jpeg)

Figure 2: Token-level GPU stall ratios during the decode phase. (Corresponds to Figure 5(b) in the submission).

## 🎬 6. Demo Video
The following video demonstrates the application running on a real device.

<div align="center">
<a href="https://github.com/SpaDec2025/AE-Appendix-files-for-paper-179/releases/download/V0.0.1/Experiment.demonstration.video.mp4">
<img src="assets\images\Video_cover.png" width="600px" />
<br>
download video(200MB MP4)
</a>
</div>