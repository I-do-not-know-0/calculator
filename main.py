from operations import plus, minus

def get_numbers():
    try:
        a = int(input('a= '))
        b = int(input('b= '))
    
        check_sign = True
        return check_sign, a, b
    except ValueError:
        print('only numbers')
        check_sign = False
        return check_sign
    


def main():
    run = True
    while run:
        check_sign, a, b = get_numbers()
        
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


if __name__ == '__main__':
    main()
    