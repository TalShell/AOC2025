

#987654321111111
#811111111111119
#234234234234278
#818181911112111
def get_topn(l,top):
    max_nb = []
    rev_lst = list(reversed(l))
    for i,e in enumerate(rev_lst):
        if rev_lst[i]>rev_lst[i+1]:
            max_nb.append(rev_lst[i])
    print(reversed(rev_lst))
    return [1]
def get_codes(data,top):
    codes = []
    for d in data:
        codes += [get_topn(d,top)]
    return codes

def main():
    part1=True
    input ="./test"
    with open(input) as f:
        data = [[int(d) for d in line.strip()] for line in f.readlines()]

    print(get_codes(data,2))

main()