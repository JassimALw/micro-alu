import gates

def half_adder(a:int,b:int):
    if a not in (0,1) or b not in (0, 1):
        raise ValueError("It must be a 0 or 1 only")
    
    s = gates.XOR(a,b)
    c = gates.AND(a,b)
    return(s,c)

#test
print(half_adder(0,0))
print(half_adder(0,1))
print(half_adder(1,0))
print(half_adder(1,1))

def full_adder(a:int, b:int, c:int):
      if a not in (0,1) or b not in (0, 1) or c not in (0,1):
        raise ValueError("It must be a 0 or 1 only")
      s:int = 0
      c_out:int = 0

      sum1, carry1 = half_adder(a,b)
      sum2, carry2 = half_adder(sum1,c)

      c_out = gates.OR(carry1, carry2)

      return (sum2, c_out)

def ALU(a:int, b:int, c:int, opcode:int):
      if a not in (0,1) or b not in (0, 1) or c not in (0,1) or opcode not in(0,1):
        raise ValueError("It must be a 0 or 1 only")
      
      
      if opcode == 0:
          return half_adder(a,b)
      
      else:
          return full_adder(a,b,c)
        
print("Testing ALU in half-adder mode (opcode = 0):")
for a in (0,1):
    for b in (0,1):
        print(f"ALU({a},{b},c=0, opcode=0) =", ALU(a,b,0,0))

print("\nTesting ALU in full-adder mode (opcode = 1):")
for a in (0,1):
    for b in (0,1):
        for c in (0,1):
            print(f"ALU({a},{b},{c}, opcode=1) =", ALU(a,b,c,1))

