def add(a, b):
    return a + b

def main():
    x = 10
    # Error 1: Undefined variable 'y'
    print(x + y)
    
    # Error 2: Signature mismatch (add takes 2 args, given 1)
    result = add(5)

if __name__ == "__main__":
    main()
