

#987654321111111
#811111111111119
#234234234234278
#818181911112111
def get_topn(l,top):
    size = len(l)
    start_pos = 0
    previous_pos = -1
    code = []
    for i in range(top):
        end_pos = size - (top-1-i)
        max = -1
        for e in range(previous_pos+1,end_pos):
            if l[e] > max:
                max = l[e]
                previous_pos = e
        code.append(max)
    code = int(''.join([str(x) for x in code]))
    print(code)
    return code


def get_codes(data,top):
    codes = 0
    for d in data:
        codes += get_topn(d,top)
    return codes

def main():
    part1=True
    input ="./in1"
    with open(input) as f:
        data = [[int(d) for d in line.strip()] for line in f.readlines()]

    print(get_codes(data,12))

main()