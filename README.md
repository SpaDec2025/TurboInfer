# Supplementary Materials

Welcome to the supplementary materials repository. This page contains the source code, Android applications (APKs), compiled model weights, additional experimental results, and demonstration videos related to our project.

---

## 📂 1. Source Code

All source code is located in the `code/` directory, which includes the following main components:

* **[Ztt Source Code](./code/ztt_source/)**: Core implementation of the Ztt algorithm.
* **[Data Fetching Scripts](./code/data_fetch/)**: Automation scripts for data retrieval to reproduce the experiments.
* **[Plotting Scripts](./code/plotting/)**: Python/Matplotlib scripts used to generate the charts and figures.

*Environment Requirements: Python 3.8+, PyTorch 1.10+*

---

## 📱 2. Android Applications (APKs)

To demonstrate the on-device performance, we provide two versions of the APK for installation and testing:

* 📥 **[Download APK (With PMU)](./apks/app_with_pmu.apk)**: The version integrated with the Performance Monitoring Unit (PMU).
* 📥 **[Download APK (Without PMU)](./apks/app_without_pmu.apk)**: The baseline version without PMU integration.

> **Installation Note**: If you are testing on a mobile device, please ensure that "Install unknown apps" is enabled in your Android settings.

---

## 🧠 3. Compiled Model Weights

We provide the compiled models used for the final on-device evaluation:

* 📥 **[Download Compiled Model (`compiled_model.bin`)](./weights/compiled_model.bin)** 

*(Note: If the compiled model size exceeds 100MB, please download the full files from [GitHub Releases](#) or [Google Drive](#).)*

---

## 📊 4. Additional Results

This section presents supplementary experimental results and high-resolution figures.

### Experiment A: Performance Comparison
![Performance Comparison](./assets/images/result1.png)
*Figure 1: Inference latency comparison across different models on mobile devices.*

### Experiment B: Energy Consumption Analysis
![Energy Consumption Analysis](./assets/images/result2.png)
*Figure 2: Accuracy analysis of energy consumption after PMU integration.*

---

## 🎬 5. Demo Video

The following video demonstrates the application running on a real device.

<video width="640" controls>
  <source src="./assets/videos/demo.mp4" type="video/mp4">
  Your browser does not support the video tag.
</video>

> 📺 **[Alternatively, click here to watch the HD demo video on YouTube](#)**

---

## 📧 Contact

Please feel free to open an issue in this repository for any questions or technical support during the double-blind review process.
