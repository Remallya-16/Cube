def cube(num):
    return num ** 3

if __name__ == "__main__":
    import sys
    num = int(sys.argv[1]) if len(sys.argv) > 1 else int(input("Enter number: "))
    print(cube(num))
