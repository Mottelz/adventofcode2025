def read_input(file_path):
	with open(file_path, 'r') as file:
		return [line.strip() for line in file.readlines() if line.strip() != '']


def parse(line):
	direction = line[0]
	count = eval(line[1:])
	return count * -1 if direction == 'L' else count


def count_end_zeros(lines):
	start_pos = 50
	highest_value = 100
	current_pos = start_pos
	zeros = 0
	for line in lines:
		value = parse(line)
		current_pos = (current_pos + value) % highest_value
		zeros += 1 if current_pos == 0 else 0
	return zeros


def count_passed_zeros(lines):
	start_pos = 50
	highest_value = 100
	current_pos = start_pos
	zeros = 0
	for line in lines:
		total_steps = parse(line)
		if total_steps > 0:
			for i in range(0, total_steps):
				current_pos += 1
				if current_pos == 100:
					current_pos = 0
					zeros += 1
		else:
			for i in range(total_steps, 0):
				current_pos -= 1
				if current_pos % highest_value == 0:
					zeros += 1
			current_pos = current_pos % highest_value
	return zeros


def main():
	data_input = read_input('input.txt')
	sol1 = count_end_zeros(data_input)
	sol2 = count_passed_zeros(data_input)
	print(f'part 1: {sol1}\npart 2: {sol2}')

if __name__ == '__main__':
	main()