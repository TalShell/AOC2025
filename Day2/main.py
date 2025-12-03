
def is_invalid(n, part1):
    size = len(str(n))
    if part1:
        if size % 2==1: # in part1 we look for symetrical numbers
            return False
        #print(n, str(n)[:size//2] , str(n)[size//2:])
        return str(n)[:size//2] == str(n)[size//2:]
    else:
        for r in range(1,size//2+1):
            if len(str(n)) % r == 0 and len(set(split_str(str(n),r))) == 1:
                #print(n, split_str(str(n),r), r)
                return True

def find_invalid_ids(d, part1=True):
    print("--> ",d)
    start=d[0]
    end=d[1]
    invalid_ids=[]
    for n in range(int(start),int(end)+1):
        if is_invalid(n, part1):
            invalid_ids.append(n)
    return invalid_ids
    

def split_str(s, size):
    return [s[start:start+size] for start in range(0,len(s),size)]

def main():
    part1 = False
    input="./in2"

    with open(input) as f:
        data = f.readlines()
        data = [line.split(',') for line in data]
        data = [item for line in data for item in line]
        data = [d.strip('\n').split('-') for d in data]
        data = [d for d in data if d!=['']]
    print(data)
    invalid_ids=[]
    
    for d in data:
        invalid_ids.extend(find_invalid_ids(d,part1))
    
    code=sum(invalid_ids)
    print(code)
main()