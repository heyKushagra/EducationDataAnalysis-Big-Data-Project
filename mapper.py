import sys

current_grade = None
current_count = 0

for line in sys.stdin:
    line = line.strip()
    grade, count = line.split("\t")
    count = int(count)

    if current_grade == grade:
        current_count += count
    else:
        if current_grade:
            print "%s\t%d" % (current_grade, current_count)
        current_grade = grade
        current_count = count

if current_grade:
    print "%s\t%d" % (current_grade, current_count)