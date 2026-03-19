#!/bin/bash

# --- Configuration Section ---
# Source file directory on the mobile phone
SRC_DIR="/data/data/ai.mlc.mlcchat"
# Temporary directory on the mobile phone
TMP_DIR="/data/local/tmp"
# Local storage directory on the computer (a folder with timestamp will be created automatically)
LOCAL_DIR="./"

# List of filenames to pull
FILES_TO_PULL=(
    "KernelTimestamp.txt"
    "OpTimeline.txt"
    "cluster0_temp.txt"
    "cluster1_temp.txt"
    "cluster2_temp.txt"
    "gpu_PMU_data.txt"
    "gpu_freq.txt"
    "gpu_temp.txt"
    "gpu_usage.txt"
)
# --- End of Configuration Section ---

# Check if adb is installed
if ! command -v adb &> /dev/null; then
    echo "Error: adb command not found. Please install adb tools first."
    exit 1
fi

# Check if device is connected
if [ -z "$(adb devices | grep -w 'device')" ]; then
    echo "Error: No connected devices detected. Please ensure the phone is connected via USB and debugging mode is enabled."
    exit 1
fi

# Check if device is rooted (Root permission is required to move files under /data/data)
if ! adb shell "su -c 'echo > /dev/null'" &> /dev/null; then
    echo "Error: The device is not rooted. Cannot move files under /data/data directory."
    exit 1
fi


# Iterate through the file list and perform move and pull operations
for filename in "${FILES_TO_PULL[@]}"; do
    src_path="$SRC_DIR/$filename"
    tmp_path="$TMP_DIR/$filename"

    echo -e "\n--- Processing file: $filename ---"

    # 1. Check if the source file exists
    if ! adb shell "su -c 'test -f \"$src_path\"'"; then
        echo "Warning: Source file $src_path does not exist"
    fi

    # 2. Move the file from source directory to temporary directory
    echo "Step 1/2: Moving file to temporary directory..."
    if adb shell "su -c 'mv -f \"$src_path\" \"$tmp_path\"'"; then
        echo "File moved successfully."
    else
        echo "Error: Failed to move file $filename"
    fi
    
    # 3. Assign 777 permissions to the file in the temporary directory
    echo "Step 2/3: Assigning 777 permissions to the file..."
    if adb shell "su -c 'chmod 777 \"$tmp_path\"'"; then
        echo "Permission modified successfully."
    else
        echo "Warning: Failed to modify permissions for file $filename, attempting to pull directly..."
    fi
    
    # 4. Pull the file from temporary directory to computer
    echo "Step 2/2: Pulling file to computer..."
    if adb pull "$tmp_path" "$LOCAL_DIR"; then
        echo "File pulled successfully."
    else
        echo "Error: Failed to pull file $filename."
    fi
done

echo -e "\nAll operations completed!"
echo "Successfully pulled files are saved in: $LOCAL_DIR"