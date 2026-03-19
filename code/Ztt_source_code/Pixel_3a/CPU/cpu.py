'''
import subprocess

little_cpu_clock_list = [300000, 576000, 748800, 998400, 1209600, 1324800, 1516800, 1612800, 1708800]
big_cpu_clock_list = [300000, 652800, 825600, 979200, 1132800, 1363200, 1536000, 1747200, 1843200, 1996800]
dir_thermal='/sys/devices/virtual/thermal'

class CPU:
	def __init__(self,idx,cpu_type,ip):
		self.idx=idx
		self.cpu_type = cpu_type
		self.ip = ip
		self.clock_data=[]
		self.temp_data=[]

		if self.cpu_type == 'b':
			self.max_freq = 9
			self.clk = 9
			self.cpu_clock_list = big_cpu_clock_list
		elif self.cpu_type == 'l':
			self.max_freq = 8
			self.clk = 8
			self.cpu_clock_list = little_cpu_clock_list
		

		fname='/sys/devices/system/cpu/cpu%s/cpufreq/scaling_max_freq' %(self.idx)
		subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'echo {self.cpu_clock_list[self.max_freq]} | tee {fname} > /dev/null'])
		fname='/sys/devices/system/cpu/cpu%s/cpufreq/scaling_min_freq' %(self.idx)
		subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'echo {self.cpu_clock_list[0]} | tee {fname} > /dev/null'])
		
	def setCPUclock(self,i):
		self.clk=i
		fname='/sys/devices/system/cpu/cpu%s/cpufreq/scaling_setspeed' %(self.idx)
		subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'echo {self.cpu_clock_list[i]} | tee {fname} > /dev/null'])
		
	def getCPUtemp(self):
		fname='{}/thermal_zone10/temp'.format(dir_thermal)
		output = subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'cat {fname}'])
		output = output.decode('utf-8')
		output = output.strip()
		return int(output)/1000

	def getCPUclock(self, idx):
		fname='/sys/devices/system/cpu/cpu%s/cpufreq/cpuinfo_cur_freq' %idx
		output = subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'cat {fname}'])
		output = output.decode('utf-8')
		output = output.strip()
		return int(output)/1000

	def getAvailableClock(self):
		for i in range(0,8):
					fname='/sys/devices/system/cpu/cpu%s/cpufreq/scaling_available_frequencies' %(i)
					output = subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'cat {fname}'])
					output = output.decode('utf-8')
					output = output.strip()

	def collectdata(self):
		self.clock_data.append(self.getCPUclock(self.idx))
		self.temp_data.append(self.getCPUtemp())

	def currentCPUstatus(self):
		fname='/sys/devices/system/cpu/online'
		with open(fname,'r') as f:
			line=f.readline()
			print(line)
			f.close()

	def getCurrentClock(self):
		if self.cpu_type == 'l':
			for i in range(0,6):
				fname='/sys/devices/system/cpu/cpu%s/cpufreq/cpuinfo_cur_freq' %(i)
				output = subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'cat {fname}'])
				output = output.decode('utf-8')
				output = output.strip()
				print('[cpu{}]{}KHz '.format(i,output),end=""),

		if self.cpu_type == 'b':
			for i in range(6,8):
				fname='/sys/devices/system/cpu/cpu%s/cpufreq/cpuinfo_cur_freq' %(i)
				output = subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'cat {fname}'])
				output = output.decode('utf-8')
				output = output.strip()
				print('[cpu{}]{}KHz '.format(i,output),end=""),

	def setUserspace(self):
		if self.cpu_type == 'l':
			for i in range(0,6):
				fname='/sys/devices/system/cpu/cpu%s/cpufreq/scaling_governor' %(i)
				subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'echo userspace > {fname}'])
				print('[cpu{}]Set userspace '.format(i),end="")

		if self.cpu_type == 'b':
			for i in range(6,8):
				fname='/sys/devices/system/cpu/cpu%s/cpufreq/scaling_governor' %(i)
				subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'echo userspace > {fname}'])
				print('[cpu{}]Set userspace '.format(i),end="")

	def setdefault(self, mode):
		if self.cpu_type == 'l':
			for i in range(0,6):
				fname='/sys/devices/system/cpu/cpu%s/cpufreq/scaling_governor' %(i)
				subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'echo {mode} > {fname}'])
				print('[cpu{}]Set {}'.format(i,mode),end="")

		if self.cpu_type == 'b':
			for i in range(6,8):
				fname='/sys/devices/system/cpu/cpu%s/cpufreq/scaling_governor' %(i)
				subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'echo {mode} > {fname}'])
				print('[cpu{}]Set {}'.format(i,mode),end="")
'''
import subprocess

#little_cpu_clock_list = [300000, 576000, 748800, 998400, 1209600, 1324800, 1516800, 1612800, 1708800]
#big_cpu_clock_list = [300000, 652800, 825600, 979200, 1132800, 1363200, 1536000, 1747200, 1843200, 1996800]
little_cpu_clock_list = [300000, 576000, 768000, 940800, 1209600, 1382400, 1555200, 1632000, 1708800]
big_cpu_clock_list = [825600, 940800, 1171200, 1286400, 1401600, 1612800, 1804800, 1920000, 2227200, 2323200]
dir_thermal = '/sys/devices/virtual/thermal'


class CPU:
	def __init__(self, idx, cpu_type, ip):
		self.idx = idx
		self.cpu_type = cpu_type
		self.ip = ip
		self.clock_data = []
		self.temp_data = []

		if self.cpu_type == 'b':
			self.max_freq = 9
			self.clk = 9
			self.cpu_clock_list = big_cpu_clock_list
		elif self.cpu_type == 'l':
			self.max_freq = 8
			self.clk = 8
			self.cpu_clock_list = little_cpu_clock_list

		fname = f'/sys/devices/system/cpu/cpu{self.idx}/cpufreq/scaling_max_freq'
		subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c',
								 f'"echo {self.cpu_clock_list[self.max_freq]} | tee {fname} > /dev/null"'])

		fname = f'/sys/devices/system/cpu/cpu{self.idx}/cpufreq/scaling_min_freq'
		subprocess.check_output(
			['adb', '-s', self.ip, 'shell', 'su', '-c', f'"echo {self.cpu_clock_list[0]} | tee {fname} > /dev/null"'])

	def setCPUclock(self, i):
		self.clk = i
		fname = f'/sys/devices/system/cpu/cpu{self.idx}/cpufreq/scaling_setspeed'
		subprocess.check_output(
			['adb', '-s', self.ip, 'shell', 'su', '-c', f'"echo {self.cpu_clock_list[i]} | tee {fname} > /dev/null"'])

	def getCPUtemp(self):
		fname = f'{dir_thermal}/thermal_zone10/temp'
		output = subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'"cat {fname}"'])
		output = output.decode('utf-8').strip()
		return int(output) / 1000

	def getCPUclock(self, idx):
		fname = f'/sys/devices/system/cpu/cpu{idx}/cpufreq/cpuinfo_cur_freq'
		output = subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'"cat {fname}"'])
		output = output.decode('utf-8').strip()
		return int(output) / 1000

	def getAvailableClock(self):
		for i in range(0, 8):
			fname = f'/sys/devices/system/cpu/cpu{i}/cpufreq/scaling_available_frequencies'
			output = subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'"cat {fname}"'])
			output = output.decode('utf-8').strip()

	def collectdata(self):
		self.clock_data.append(self.getCPUclock(self.idx))
		self.temp_data.append(self.getCPUtemp())

	def currentCPUstatus(self):
		fname = '/sys/devices/system/cpu/online'
		with open(fname, 'r') as f:
			line = f.readline()
			print(line)
			f.close()

	def getCurrentClock(self):
		if self.cpu_type == 'l':
			for i in range(0, 6):
				fname = f'/sys/devices/system/cpu/cpu{i}/cpufreq/cpuinfo_cur_freq'
				output = subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'"cat {fname}"'])
				output = output.decode('utf-8').strip()
				print(f'[cpu{i}]{output}KHz ', end="")

		if self.cpu_type == 'b':
			for i in range(6, 8):
				fname = f'/sys/devices/system/cpu/cpu{i}/cpufreq/cpuinfo_cur_freq'
				output = subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'"cat {fname}"'])
				output = output.decode('utf-8').strip()
				print(f'[cpu{i}]{output}KHz ', end="")

	def setUserspace(self):
		if self.cpu_type == 'l':
			for i in range(0, 6):
				fname = f'/sys/devices/system/cpu/cpu{i}/cpufreq/scaling_governor'
				subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'"echo userspace > {fname}"'])
				print(f'[cpu{i}]Set userspace ', end="")

		if self.cpu_type == 'b':
			for i in range(6, 8):
				fname = f'/sys/devices/system/cpu/cpu{i}/cpufreq/scaling_governor'
				subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'"echo userspace > {fname}"'])
				print(f'[cpu{i}]Set userspace ', end="")

	def setdefault(self, mode):
		if self.cpu_type == 'l':
			for i in range(0, 6):
				fname = f'/sys/devices/system/cpu/cpu{i}/cpufreq/scaling_governor'
				subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'"echo {mode} > {fname}"'])
				print(f'[cpu{i}]Set {mode}', end="")

		if self.cpu_type == 'b':
			for i in range(6, 8):
				fname = f'/sys/devices/system/cpu/cpu{i}/cpufreq/scaling_governor'
				subprocess.check_output(['adb', '-s', self.ip, 'shell', 'su', '-c', f'"echo {mode} > {fname}"'])
				print(f'[cpu{i}]Set {mode}', end="")
