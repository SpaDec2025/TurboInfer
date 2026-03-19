'''
import subprocess

gpu_clock_list=[180000000, 267000000, 355000000, 430000000]
dir_thermal='/sys/devices/virtual/thermal'

class GPU:
    def __init__(self,ip):
        self.clk=3
        self.clock_data=[]
        self.temp_data=[]
        self.ip = ip
        
        fname='/sys/class/kgsl/kgsl-3d0/devfreq/max_freq'
        subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'echo {gpu_clock_list[3]} > {fname}'])
        fname='/sys/class/kgsl/kgsl-3d0/devfreq/min_freq'
        subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', '\"echo', f'echo {gpu_clock_list[0]} > {fname}'])
		
    def setGPUclock(self,i):
        self.clk=i
        fname='/sys/class/kgsl/kgsl-3d0/devfreq/userspace/set_freq'
        subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'echo {gpu_clock_list[i]} > {fname}'])
		
    def getGPUtemp(self):
        fname='{}/thermal_zone10/temp'.format(dir_thermal)
        output = subprocess.check_output(['adb', '-s', self.ip, 'shell',  'su', '-c', f'cat {fname}'])
        output = output.decode('utf-8')
        output = output.strip()
        return int(output)/1000

    def getGPUclock(self):
        fname='/sys/class/kgsl/kgsl-3d0/devfreq/cur_freq'
        output = subprocess.check_output(['adb', '-s', self.ip, 'shell',  'su', '-c', f'cat {fname}'])
        output = output.decode('utf-8')
        output = output.strip()
        return int(output)/1000000

    def collectdata(self):
        self.clock_data.append(self.getGPUclock())
        self.temp_data.append(self.getGPUtemp())

    def setUserspace(self):
        fname='/sys/class/kgsl/kgsl-3d0/devfreq/governor'
        subprocess.check_output(['adb', '-s', self.ip, 'shell',  'su', '-c', f'echo userspace > {fname}'])
        print('[gpu]Set userspace')
    
    def setdefault(self):
        fname='/sys/class/kgsl/kgsl-3d0/devfreq/governor'
        subprocess.check_output(['adb', '-s', self.ip, 'shell',  'su', '-c', f'echo msm-adreno-tz > {fname}'])
        print('[gpu]Set msm-adreno-tz')
    
    def getCurrentClock(self):
        fname='/sys/class/kgsl/kgsl-3d0/devfreq/cur_freq'
        output = subprocess.check_output(['adb', '-s', self.ip, 'shell',  'su', '-c', '\"cat', fname+"\""])
        output = output.decode('utf-8')
        output = output.strip()
        print('[gpu]{}Hz'.format(output))
'''
import subprocess

#gpu_clock_list = [180000000, 267000000, 355000000, 430000000]
gpu_clock_list = [257000000, 345000000, 427000000, 499200000, 585000000]
dir_thermal = '/sys/devices/virtual/thermal'

class GPU:
    def __init__(self, ip):
        self.clk = 4
        self.clock_data = []
        self.temp_data = []
        self.ip = ip

        # Set maximum frequency
        #fname = f'/sys/class/kgsl/kgsl-3d0/devfreq/max_freq'
        fname = f'/sys/class/kgsl/kgsl-3d0/max_pwrlevel'
        #subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'"echo {gpu_clock_list[3]} | tee {fname} > /dev/null"'])
        subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'"echo {0} | tee {fname} > /dev/null"'])  # 0 means the highest level

        # Set minimum frequency
        #fname = f'/sys/class/kgsl/kgsl-3d0/devfreq/min_freq'
        fname = f'/sys/class/kgsl/kgsl-3d0/min_pwrlevel'
        #subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'"echo {gpu_clock_list[0]} | tee {fname} > /dev/null"'])
        subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'"echo {4} | tee {fname} > /dev/null"'])  # 4 means the lowest level

    def setGPUclock(self, i):
        self.clk = i - 1
        #fname = f'/sys/class/kgsl/kgsl-3d0/devfreq/userspace/set_freq'
        fname = f'/sys/class/kgsl/kgsl-3d0/max_pwrlevel'
        #subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'"echo {gpu_clock_list[i]} | tee {fname} > /dev/null"'])
        subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'"echo {5 - i} | tee {fname} > /dev/null"'])
        # Previously, setting 0 meant 257000000; now echo 4 keeps frequency at or below 257000000

    def getGPUtemp(self):
        fname = f'{dir_thermal}/thermal_zone10/temp'
        output = subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'"cat {fname}"'])
        output = output.decode('utf-8').strip()
        return int(output) / 1000

    def getGPUclock(self):
        fname = f'/sys/class/kgsl/kgsl-3d0/devfreq/cur_freq'
        output = subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'"cat {fname}"'])
        output = output.decode('utf-8').strip()
        return int(output) / 1000000

    def collectdata(self):
        self.clock_data.append(self.getGPUclock())
        self.temp_data.append(self.getGPUtemp())

    def setUserspace(self):
        fname = f'/sys/class/kgsl/kgsl-3d0/devfreq/governor'
        subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'"echo userspace > {fname}"'])
        print('[gpu] Set userspace')

    def setdefault(self):
        fname = f'/sys/class/kgsl/kgsl-3d0/devfreq/governor'
        subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'"echo msm-adreno-tz | tee {fname} > /dev/null"'])
        print('[gpu] Set msm-adreno-tz')

    def getCurrentClock(self):
        fname = f'/sys/class/kgsl/kgsl-3d0/devfreq/cur_freq'
        output = subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'"cat {fname}"'])
        output = output.decode('utf-8').strip()
        print(f'[gpu] {output} Hz')
