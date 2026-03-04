def decorater(func):
    print('----------->1')
    def wrapper():
        func()
        print('刷漆')
        print('铺砖')
        print('家具')

    print('----------->2')
    return wrapper

@decorater #等价 house = decorater(house)
def house():
    print('毛坯房.....')

house()