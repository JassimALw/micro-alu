def AND(a,b):
     if a not in (0,1) or b not in (0, 1):
        raise ValueError("It must be a 0 or 1 only")
     return a * b

def NAND(a,b):
     if a not in (0,1) or b not in (0, 1):
        raise ValueError("It must be a 0 or 1 only")
     return 1 - AND(a,b)

def NOT(a):
     if a not in (0,1):
        raise ValueError("It must be a 0 or 1 only")
     return NAND(a,a)

def OR(a,b):
     if a not in (0,1) or b not in (0, 1):
        raise ValueError("It must be a 0 or 1 only")
     return NAND( NAND(a,a), NAND(b,b))

def XOR(a,b):
     if a not in (0,1) or b not in (0, 1):
        raise ValueError("It must be a 0 or 1 only")
     return AND(OR(a,b), NAND(a,b))










