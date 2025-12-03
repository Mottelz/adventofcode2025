def read_file(filename):
	with open(filename, 'r') as file:
		return [line.strip() for line in file.readlines() if line.strip() != '']


def parse_range(raw):
	out = raw.split('-')
	return int(out[0]), int(out[1])


def solve1(raw_ranges):
	invalid_ids = []
	for line in raw_ranges:
		start, end = parse_range(line)
		for pid in range(start, end + 1):
			temp = str(pid)
			if len(temp) % 2 != 0:
				continue
			p1 = temp[:int(len(temp)/2)]
			p2 = temp[int(len(temp)/2):]
			if p1 == p2:
				invalid_ids.append(pid)
	return sum(invalid_ids)


def solve2(raw_ranges):
	invalid_ids = []
	for line in raw_ranges:
		start, end = parse_range(line)
		for pid in range(start, end + 1):
			temp_id = str(pid)
			len_to_check = []
			for i in range(1, (len(temp_id) // 2) + 1):
				if len(temp_id) % i == 0:
					len_to_check.append(i)
			for check in len_to_check:
				pattern = temp_id[:check]
				temp_count = check
				is_invalid = True
				while temp_count < len(temp_id) and is_invalid:
					if temp_id[temp_count:temp_count+check] != pattern:
						is_invalid = False
					temp_count += check
				if is_invalid:
					invalid_ids.append(pid)
					break
	return sum(invalid_ids)


def main():
	raw_input = read_file('input.txt')
	sol1 = solve1(raw_input)
	sol2 = solve2(raw_input)
	print(f"Solution 1: {sol1}, Solution 2: {sol2}")


if __name__ == '__main__':
	main()