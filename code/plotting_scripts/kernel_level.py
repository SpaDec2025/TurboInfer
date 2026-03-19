#Kernel_Interval_box

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import os
import re
import math
from matplotlib.colors import BoundaryNorm
from matplotlib import rcParams
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap
import random

color1 = "#D2F1DC"
color2 = "#518463"
color3 = "#254750"

plt.rcParams['font.family'] = 'Times New Roman'


File_Path = "../data/kernel_level.txt"

if not os.path.exists(File_Path):
    print(File_Path, "does not exist")

with open(File_Path, 'r', encoding='utf-8') as file:
    lines = file.readlines()


figsize        = (30,5)
dot_linewidth  = 0.2
l_linewidth    = 4
alpha          = 0.4
c_fontsize     = 40
c_labelsize    = 45
x_label_size   = 30
y_label_size   = 30
x_tick_size    = 23
y_tick_size    = 30
Parameter_between = 50 
Phone_between = 15
Model_between = 80

offset_x =  5            
text_size = 30
dot_color =(242,242,242)

def rgb_to_normalized(rgb):
    return tuple(x / 255 for x in rgb)

Models = [
          "Phi-3.5-mini-instruct-q4f16_0-MLC",  
          "Qwen2.5-0.5B-Instruct-q4f16_1-MLC",
          "Llama-3.2-1B-Instruct-q4f16_1-MLC",
          "Qwen2.5-1.5B-Instruct-q4f16_1-MLC",
          "SmolLM2-1.7B-Instruct-q4f32_1-MLC", 
          "gemma-2-2b-it-q4f16_1-MLC",
          "RedPajama-INCITE-Chat-3B-v1-q4f16_1-MLC",
          "Llama-3.2-3B-Instruct-q4f16_0-MLC",
          "Llama-2-7b-chat-hf-q4f32_1-MLC",
          "Qwen2.5-7B-Instruct-q4f16_1-MLC",
          "Mistral-7B-Instruct-v0.3-q4f16_1-MLC"
        ]

Models_l = [
            "Phi\n-3.5-mini",
            "Qwen2.5\n-0.5B",
            "Llama\n-3.2-1B",
            "Qwen2.5\n-1.5B",
            "SmolLM2\n-1.7B",
            "gemma\n-2-2b",
            "RedPa\njama-3B",
            "Llama\n-3.2-3B",
            "Llama\n-2-7B",
            "Qwen2.5\n-7B",
            "Mistral\n-7B"
            ]

Phones = ["OnePlus8","GalaxyNote10","OnePlus9RT",'OnePlus10',"xiaomi14"]

parameter_B_dict = {0.38:0.38,
		   0.5:0.5,
		   1.0:1.0,
		   1.1:1.1,
		   1.5:1.5,
		   1.7:1.7,
		   2.0:2.0,
		   3.0:3.0,
		   7.0:7.0} 

result = []
for each in lines:
    parts = each.split(',')
    phone = parts[0]
    model = parts[1] 
    avg_interval = round(float(re.sub(r'[^\d.]', '', parts[3])), 2)
    idle_percentage = round(float(re.sub(r'[^\d.]', '', parts[5])), 2)
    pattern = r'\d+(\.\d+)?[bB]'
    parameter = ''
    match = re.search(pattern,model)
    if match:
        parameter = match.group().replace('b','B')
    else:
        parameter = '0.38B'
    parameter_float = parameter_B_dict[float(parameter.split('B')[0])]
    result.append([phone, model, avg_interval, idle_percentage, parameter_float])  

parameter_B = [i[-1] for i in result]
unique_parameter_B = sorted(set(parameter_B))

x_d = [(-1)*Phone_between*int(len(Phones)/2) + i * Phone_between + (0.5*Phone_between if len(Phones)%2 == 0 else 0) for i in range(len(Phones))]
x_p = [Parameter_between + i * Parameter_between for i in range(len(unique_parameter_B))]
x_m = [Model_between + i * Model_between for i in range(len(Models))]

x_m[8] = x_m[8]-30
x_m[9] = x_m[9]-60
x_m[10] = x_m[10]-90

Phones_x = dict(zip(Phones, x_d))
Parameter_x = dict(zip(unique_parameter_B, x_p))
Models_x = dict(zip(Models, x_m))
Models_l_x = dict(zip(Models_l, x_m))

Phone_l = {
 "OnePlus8": 'D1',
 "GalaxyNote10": 'D2',
 "OnePlus9RT": 'D3',
 'OnePlus10': 'D4',
 "xiaomi14": 'D5'   
}

Model_Phone_x = {
    "Phi-3.5-mini-instruct-q4f16_0-MLC":{
        'OnePlus9RT':-1*Phone_between,
        'OnePlus10':0,
        'xiaomi14':1*Phone_between
    },  
    "Qwen2.5-0.5B-Instruct-q4f16_1-MLC":{
        "OnePlus8": -2*Phone_between,
        "GalaxyNote10": -1*Phone_between,
        "OnePlus9RT": 0,
        'OnePlus10': 1*Phone_between,
        "xiaomi14": 2*Phone_between 

    },
    "Llama-3.2-1B-Instruct-q4f16_1-MLC":{
        "OnePlus9RT": -1*Phone_between,
        'OnePlus10': 0,
        "xiaomi14": 1*Phone_between 
    },
    #"TinyLlama-1.1B-Chat-v0.4-q4f32_1-MLC",
    "Qwen2.5-1.5B-Instruct-q4f16_1-MLC":{
        "OnePlus8": -2*Phone_between,
        "GalaxyNote10": -1*Phone_between,
        "OnePlus9RT": 0,
        'OnePlus10': 1*Phone_between,
        "xiaomi14": 2*Phone_between 
    },
    "SmolLM2-1.7B-Instruct-q4f32_1-MLC":{
        "OnePlus9RT": -1*Phone_between,
        'OnePlus10': 0,
        "xiaomi14": 1*Phone_between 
    }, 
    "gemma-2-2b-it-q4f16_1-MLC":{
        "OnePlus8": -2*Phone_between,
        "GalaxyNote10": -1*Phone_between,
        "OnePlus9RT": 0,
        'OnePlus10': 1*Phone_between,
        "xiaomi14": 2*Phone_between 
    },
    "RedPajama-INCITE-Chat-3B-v1-q4f16_1-MLC":{
        "OnePlus8": -2*Phone_between,
        "GalaxyNote10": -1*Phone_between,
        "OnePlus9RT": 0,
        'OnePlus10': 1*Phone_between,
        "xiaomi14": 2*Phone_between 
    },
    #"stablelm-3b-4e1t-q4f16_1-MLC":,
    "Llama-3.2-3B-Instruct-q4f16_0-MLC":{
        "OnePlus9RT": -1*Phone_between,
        'OnePlus10': 0,
        "xiaomi14": 1*Phone_between
    },
    "Llama-2-7b-chat-hf-q4f32_1-MLC":{
        'OnePlus10': -0.5*Phone_between,
        "xiaomi14": 0.5*Phone_between 
    },
    "Qwen2.5-7B-Instruct-q4f16_1-MLC":{
        'OnePlus10': -0.5*Phone_between,
        "xiaomi14": 0.5*Phone_between 
    },
    "Mistral-7B-Instruct-v0.3-q4f16_1-MLC":{
        "OnePlus9RT": -1*Phone_between,
        'OnePlus10': 0,
        "xiaomi14": 1*Phone_between 
    }   


}


latency_min  = 0 
latency_max  = 1402.53
x_new_min = 40
x_new_max = 1500

max_value_index = max(enumerate(result), key=lambda x: x[1][2])[0]

def log_map(value, old_min=latency_min , old_max=latency_max, new_min=x_new_min, new_max=x_new_max):
    if old_max == old_min:
        raise ValueError("error!")

    if value < old_min:
        raise ValueError("error!")
    
    old_range = old_max - old_min
    new_range = new_max - new_min

    log_value = math.log(value - old_min + 1) 
    log_old_range = math.log(old_range + 1)

    new_value = (log_value / log_old_range) * new_range + new_min
    return new_value


plt.figure(figsize=figsize)

x_points = np.array([])
y_points = np.array([])
colors = []
size = []
linewidths = []
alphas = []

temp = 0

data = []

for item in result:
    if item[2] > 0.0000001 and item[1] != "TinyLlama-1.1B-Chat-v0.4-q4f32_1-MLC" and item[1]!= "stablelm-3b-4e1t-q4f16_1-MLC":
        data.append(item)
        x_points = np.append(x_points, Model_Phone_x[item[1]][item[0]]+Models_x[item[1]]+random.uniform(-offset_x, offset_x))
        y_points = np.append(y_points, item[3])
        size.append(log_map(item[2]))
        colors.append(rgb_to_normalized(dot_color))
        linewidths.append(dot_linewidth)
        alphas.append(alpha)

plt.scatter(
    x_points, y_points,
    s=size,
    color=colors,
    linewidths=linewidths,
    alpha=alphas,
    edgecolors='black'
)

data = np.array(data)
result_array = data
minor_xlabel = []
minor_xlabel_x = []

for item in Models:
    for each in Phones:
        filtered_rows = result_array[(result_array[:, 0] == str(each))&(result_array[:, 1] == str(item))]
        data_to_plot = filtered_rows[:, 3].astype(float)
        if(len(data_to_plot)==0):
            continue
        minor_xlabel.append(Phone_l[each])
        minor_xlabel_x.append(Model_Phone_x[item][each]+Models_x[item])
        plt.boxplot(data_to_plot,
        positions=[Model_Phone_x[item][each]+Models_x[item]], 
        widths=13,
        patch_artist=False, 
        showfliers=False,      
        boxprops=dict(color='black', linewidth=2), 
        whiskerprops=dict(color='red', linewidth=1.5, linestyle="--"), 
        capprops=dict(color='red', linewidth=2),  
        medianprops=dict(color='red', linewidth=3)  
        )



plt.ylabel("GPU stall ratio(%)", fontsize=y_label_size)
plt.yticks([0, 20, 40, 60, 80, 100])
plt.ylim(-5,105)  
plt.xlim(40,830)


for M in Models_l:
    x = Models_l_x[M]
    plt.gca().text(x,-15, M, ha='center', va='top', fontsize=text_size)

plt.gca().set_xticks(minor_xlabel_x) 
plt.gca().set_xticklabels(minor_xlabel,ha='center') 


plt.tick_params(axis='x', labelsize=x_tick_size)  
plt.tick_params(axis='y', labelsize=y_tick_size)  

plt.savefig("../../assets/images/kernel_stall.pdf", format='pdf', bbox_inches='tight')
