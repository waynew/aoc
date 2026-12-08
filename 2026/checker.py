missing = set()
with open('/tmp/missing.txt') as f:
    missing.update(l.strip() for l in f if l.strip())

with open('data.txt') as f:
    for line in f:
        misses = [m for m in missing if m in line.split()]
        if misses:
            print(f"{';'.join(misses)} - {line}", end='')
