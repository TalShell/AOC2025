

def puzzle1(dial:int,operatrions:[]):
    code = 0
    for op in operatrions:
        dial = (dial+op)%100
        print(dial)
        if dial == 0:
            code +=1
    return code

def puzzle2(dial:int,operatrions:[]):
    code = 0
    for op in operatrions:
        code +=abs(op)//100
        if op>0:
            op = op%100
        else:
            op = op%100-100
        print("code+ ",code," :",dial,op, dial+op, (dial+op)%100)

        if op +dial > 100 or op + dial <0  and dial!=0:
            code +=1
        
        dial = (dial+op)%100

        if dial == 0:
            code +=1

    return code

def main():
    
    with open("./in2") as f:
        data = [line.strip('\n') for line in f.readlines()]
    
    operatrions=[]
    for op in data:
        if 'L' in op:
            operatrions.append(-int(op.strip('L')))
        if 'R' in op:
            operatrions.append(int(op.strip('R')))
    #print("puzzle1: ",puzzle1(50,operatrions))
    print("puzzle2: ",puzzle2(50,operatrions))

main()