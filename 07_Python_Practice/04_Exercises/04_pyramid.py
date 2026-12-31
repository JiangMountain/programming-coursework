while(True):
    height=int(input('height: '))
    if(height>1 and height<9):
        j = height
        sub = 0
        for i in range(height):
            j-=1
            sub+=1
            for k in range(j):
                print(' ',end='')
            for l in range(sub):
                print('#',end='')
            print( )
    else:
        print('error')