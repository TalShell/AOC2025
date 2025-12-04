

def format(data):
    for y in range(len(data)):
        line = '|'
        for x in range(len(data[0])):
            line +=f" {data[y][x]} |"
        print(line)

def is_valid(e, m, data):
    (y,x) = e[0]+m[0],e[1]+m[1]
    height = len(data)
    width = len(data[0])
    return ( y>=0 and y < height) and (x>=0 and x < width) and data[y][x]=="@"

def is_accessible(data, e, max=4):
    count_rolls = 0
    for m in [(0,1),(0,-1),(1,0),(-1,0),(1,1),(-1,1),(1,-1),(-1,-1)]:
        if is_valid(e,m,data):
            count_rolls +=1
    return count_rolls <4

def mark_access(data, remove=False):
    height = len(data)
    width = len(data[0])
    nb_access = 0
    for y in range(height):
        for x in range(width):
            e =(y,x)
            if data[y][x] == ".":
                continue
            if is_accessible(data,e):
                if remove:
                    data[y][x] = "."
                nb_access +=1
    return nb_access
def main():
    input="./in2"
    with open(input) as f:
        data = [line.strip() for line in f.readlines() ]
        data = [[x for x in line] for line in data]

    nb_access =0
    
    while True:
        nb= mark_access(data, True)
        if nb == 0:
            print("stop")
            break
        nb_access +=nb
        #print("continue: +",nb)
    print(nb_access)
    #format(data)

main()