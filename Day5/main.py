



def process_ranges(ranges):
    intersection=[]
    for r in ranges:
        x,y = [int(s) for s in r.split('-')]
        intersection.append(range(x,y+1))
    return intersection

def range_union(r1, r2):
    s1, e1 = r1[0], r1[-1]
    s2, e2 = r2[0], r2[-1]
    
    if e1 < s2  or e2 < s1:
        return sorted([r1, r2], key=lambda r: r[0])
    
    merged_start = min(s1, s2)
    merged_end = max(e1, e2)
    return [range(merged_start, merged_end)]


def main():
    input ="./test"
    with open(input) as f:
        data =[line.strip() for line in f.readlines()]
    
    ranges = [line for line in data if '-' in line ]
    ids = set([int(line) for line in data if '-' not in line and line !=''])
    print(ranges)
    fresh_ids = sorted(process_ranges(ranges), key=lambda r: r[0])
    print(fresh_ids)
    #print(ids)
    # part1
    nb_fresh = 0
    for id in ids:
        for r in fresh_ids:
            if id in r:
                nb_fresh +=1
                break
    #print(nb_fresh)

    # part2:
    unions = set() 
    for i, r in enumerate(fresh_ids):
        for s in fresh_ids[i+1:]: 
            runion = range_union(r, s)
            unions.add((runion[0][0], runion[0][-1]))

    unions = [range(start, end + 1) for start, end in unions]


    print(unions)
main()