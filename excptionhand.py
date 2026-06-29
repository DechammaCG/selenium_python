def func1(a,b):
    try:
        res = a/b
        print(res)
    except ZeroDivisionError as e:
        print(e)
    print(a)

func1(2,0)