import argparse

parser = argparse.ArgumentParser()

# Налаштовуємо аргументи
parser.add_argument('numbers', type=int, nargs='*')
parser.add_argument('-f', '--file', type=str)
parser.add_argument('-o', '--output', type=str)

args = parser.parse_args()

all_numbers = []

# Збираємо числа з командного рядка
if args.numbers:
    all_numbers.extend(args.numbers)

# Збираємо числа з файлу
if args.file:
    with open(args.file, 'r') as f:
        for line in f:
            if line.strip():
                all_numbers.append(int(line.strip()))
                    
total = sum(all_numbers)

# Виводимо результат
if args.output:
    with open(args.output, 'w') as f:
        f.write(str(total))
else:
    print(total)