"""Exact finite-barrier checks on the embedded contact and distance chain."""
from fractions import Fraction
from itertools import product
from math import comb


def reward(p, k, limit, power, start=4):
    """Expected terminal reward with endpoints 0 and limit absorbing.

    For power zero pay 1 only on reaching limit before a tick.
    Otherwise pay D**power only on a tick before the barrier.
    Solve by rational tridiagonal elimination over states 1,...,limit-1.
    """
    slope, const = Fraction(0), Fraction(0)
    rows = []
    for d in range(1, limit):
        left, right = (1-p)*d, p*d
        den = k+d-left*slope
        payout = k*d**power if power else 0
        const, slope = (payout+left*const)/den, right/den
        rows.append((const, slope))
    result = Fraction(power==0)
    for a,b in reversed(rows[start-1:]):
        result = a+b*result
    return result


def main():
    total=0
    for percent, k, limit in product((60,80,95,100), (1,4), (8,16,32,64,128,256)):
        p=Fraction(percent,100)
        alpha=2*p-1
        values=[reward(p,k,limit,r) for r in range(7)]
        for r in range(1,7):
            lower = sum(comb(r,j)*(alpha if j%2 else 1)*values[r+1-j] for j in range(2,r+1))
            lhs=(k-r*alpha)*values[r]
            rhs=k*(4**r-limit**r*values[0])+lower
            if lhs != rhs:
                raise AssertionError((p,k,limit,r,lhs,rhs))
            total+=1
        if percent==100 and k==1 and values[0]!=Fraction(4,limit):
            raise AssertionError("pure split tail")
        if limit==256:
            print(f"{percent:3} {k} hit barrier {float(values[0]):.6g}, "
                  f"first moment below barrier {float(values[1]):.6f}")
    print(total,"exact moment identities passed")


if __name__ == "__main__":
    main()
