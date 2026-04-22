# def hello(name: str):
#     print(f"hello, {name}")


# name = 'Max'   
# hello(name=name)



def plus(a, b):
    print(a + b)
    
def minus(a, b):
    print(a - b)

run = True
while run:

    try:
        a = int(input('a= '))
        b = int(input('b= '))
        
        # if a.isnumeric():
        #     print('ok')
        # else:
        #     print('not ok')
        
        
        check_sign = True
    except ValueError:
        print('only numbers')
        check_sign = False
    # finally:
    #     print('finally')
        
    while check_sign:

        sign = input('+ or - ')
        
        if sign == '+':
            plus(a, b)
            break
        elif sign == '-':
            minus(a, b)
            break
        else:
            print('wrong sign')



  
# a = "23".isnumeric()  
# print(a)

