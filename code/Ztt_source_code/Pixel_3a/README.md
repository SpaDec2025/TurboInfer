# zTT for MLC-Chat

We modified the zTT method to control the inference-time power consumption of the MLC-LLM framework for
comparison with our TurboInfer method. The following outlines the steps for training and deploying the zTT method.

### Device Setup

Running the zTT method requires a smartphone powered by a Monsoon Power Monitor, as well as a PC (e.g., a laptop or desktop) that runs both the client and the agent server. The PC and the smartphone are connected to the same Wi-Fi network, and the PC connects to the smartphone through Wi-Fi debugging.

 1. On smartphone with battery detached:
    Install WiFi-adb application from the link:
    https://play.google.com/store/apps/details?id=com.origiq.wirelessadb
 2. On client & agent server PC:
    ```bash
    cd zTT / Pixel_3a
    pip install -r requirements . txt
    ```


### Code Modifications to zTT

Our implementation has been released at here. It is built upon the open-source zTT algorithm with several modifications. First, we modified */ztt/Pixel_3a/SurfaceFlinger/get_duration.py* to extract duration information from logcat via ADB commands, and used this metric to replace the original FPS as one component of the reinforcement learning state vector. Second, we queried the available GPU frequencies using *cat /sys/class/kgsl/kgsl-3d0/devfreq/available_frequencies* and updated them in */ztt/Pixel_3a/GPU/gpu.py*. Third, we modified MLC-LLM so that it periodically outputs the prefill and decode durations to logcat.


### Applying zTT for Regulation
For each smartphone, training is required before applying zTT-based power regulation. The command used for training is identical to that used for execution, and the trained model is stored at */ztt/Pixel_3a/save_model/model.h5*. Before execution, first start WiFi-ADB and check the IP address of the device, and then launch the MLC-LLM app.


```bash
python agent.py

# start client device
client.py [-h] --app mlcchat [--exp_time EXP_TIME]
                      --server_ip SERVER_IP [--server_port SERVER_PORT]
                      --target_fps TARGET_FPS --pixel_ip PIXEL_IP

optional arguments:
  -h, --help                        # show this help message and exit
  --app mlcchat                     # Application name for learning
  --exp_time EXP_TIME               # Time steps for learning
  --server_ip SERVER_IP             # Agent server IP
  --server_port SERVER_PORT         # Agent server port number
  --target_duration TARGET_DURATION # Target DURATION
  --pixel_ip PIXEL_IP               # Pixel device IP for connecting device via adb

# for example
python client_nopower.py --app call --exp_time 60 --server_ip 192.168.3.23 --target_fps 150 --pixel_ip 192.168.3.30
```

After enabling zTT, run MLC-LLM inference. The power monitor is used to measure the power consumption of the prefill and decode phases under zTT-based optimization, while the corresponding prefill and decode speeds are obtained from the MLC-LLM app.