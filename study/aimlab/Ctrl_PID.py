from dataclasses import dataclass

@dataclass
class Ctrl_PID:
	p: float = 0.0
	i: float = 0.0
	d: float = 0.0
	target: float = 0.0
	now: float = 0.0

	MAX: float = 0.0

	error: float = 0.0
	prev_error: float = 0.0
	prev_prev_error: float = 0.0

	pout: float = 0.0
	iout: float = 0.0
	dout: float = 0.0
	out: float = 0.0



	def pid_limit(self):
		# 输出限幅
		if self.out >= self.MAX:
			self.out = self.MAX
		if self.out <= -self.MAX:
			self.out = -self.MAX

	def pid_cal(self, target: float = None, now: float = None):
		# 计算当前偏差
		if target is not None:
			self.target = target
		if now is not None:
			self.now = now

		self.error = self.target - self.now

		self.pout = self.p * (self.error - self.prev_error)
		self.iout = self.i * self.error
		self.dout = self.d * (self.error - 2 * self.prev_error + self.prev_prev_error)
		self.out += self.pout + self.iout + self.dout

		# 记录前两次偏差
		self.prev_prev_error = self.prev_error
		self.prev_error = self.error

		self.pid_limit()
		return self.out

	def reset(self):
		self.error = 0.0
		self.prev_error = 0.0
		self.prev_prev_error = 0.0

		self.pout = 0.0
		self.iout = 0.0
		self.dout = 0.0
		self.out = 0.0







