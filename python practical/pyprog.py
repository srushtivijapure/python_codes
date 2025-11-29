for i in range(1,100):
    sqr=i*i
    sum_no=0
    while(sqr>0):
        rem=sqr%10
        sum_no+=rem
        sqr//=10
    if(sum_no==i):
        print(i,"is neon")
    else:
        print(i,"isn't neon")
