missing = set()
with open('/tmp/missing.txt') as f:
    missing.update(l.strip() for l in f if l.strip())

known = {line.strip() for line in open('/tmp/known.txt') if line.strip()}


with open('data.txt') as f:
    for line in f:
        misses = [m for m in missing if m in line.split()]
        non = [k for k in known if k in line.split()]
        if misses:
            print(f"{';'.join(misses)} - {':'.join(non) or 'nope'}\n\t{line}", end='')
