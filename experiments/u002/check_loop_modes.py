"""U-002c.02. Expand the full induced metric and verify the mode reduction."""

import sympy as sp


def check(expr, label):
    test = sp.factor(expr)
    if test != 0:
        raise AssertionError((label, test))


def quadratic(static):
    a, r, K, T, n, ell = sp.symbols("a r K T n ell", positive=True)
    eps, u, ut, ux, zt, zx, vt, vx = sp.symbols("eps u ut ux zt zx vt vx")
    # eps tracks perturbation order. Flat c=1.
    if static:
        gtt = -1+eps**2*(ut**2+zt**2)
        gtx = eps**2*(ut*ux+zt*zx)
        gxx = (r+eps*u)**2+eps**2*(ux**2+zx**2)
        dt = eps*n*vt/r
        dx = n*(1+eps*vx/r)
        K = 2*T*r**2/n**2
    else:
        gtt = -a**2+eps**2*zt**2
        gtx = eps**2*zt*zx
        gxx = r**2+eps**2*zx**2
        dt = ell*a/r
        dx = n

    area = sp.sqrt(gtx**2-gtt*gxx)
    kinetic = (gxx*dt**2-2*gtx*dt*dx+gtt*dx**2)
    L = -area*T+K*kinetic/(2*area)
    change = sp.diff(L, eps, 2).subs(eps, 0)/2
    if static:
        check(change-T*r*(ut**2+vt**2+zt**2-(u-vx)**2/r**2), "static action")
        # Indices of Fourier strain (1, -im).
        m = sp.symbols("m", real=True)
        strain = sp.Matrix([[1, -sp.I*m]])
        lam = sp.symbols("lam")
        check((strain.H*strain-lam*sp.eye(2)).det()-lam*(lam-1-m*m), "in-plane")
    else:
        b = K*(n**2+ell**2)/2
        P = r*(T+b/r**2)/a
        C = a*(T-b/r**2)/r
        D = n*ell*K/r**2
        check(change-(P*zt**2-C*zx**2-2*D*zt*zx)/2, "normal action")
        check(sp.diff(L, eps).subs(eps, 0), "normal first variation")
        check(L.subs(eps, 0)-K*ell*dt+a*r*(T+b/r**2), "fixed charge")


def mode():
    m, h, dh, d, chi, a, b, E, r = sp.symbols("m h dh d chi a b E r")
    v, dv, ddv = sp.symbols("v dv ddv")
    shift = sp.I*m*h
    z1 = dv+shift*v
    z2 = ddv+2*shift*dv+(shift**2+sp.I*m*dh)*v
    eq = z2-2*shift*z1-sp.I*m*dh*v+m**2*(1-d**2)*v/4
    check(eq.subs(h, chi*d/2)-ddv-m**2*(1-(1-chi**2)*d**2)*v/4, "rotation")
    s, z = sp.symbols("s z", real=True)
    den = 1+s*s+2*s*sp.cos(z)
    rad = sp.sqrt(den)
    ratio = (1-s*s)/den
    check(sp.trigsimp(sp.diff(rad, z, 2)/rad+(1-ratio**2)/4), "tilt")
    u, w, x, y = sp.symbols("u w x y")
    half = sp.Matrix([[u, w], [x, y]])
    mirror = sp.Matrix([[y, w], [x, u]])
    check((mirror*half).trace()-2*half.det()-4*w*x, "trace")


if __name__ == "__main__":
    quadratic(True)
    quadratic(False)
    mode()
    print("two world-sheet expansions, strain, phase rotation, tilt and trace checked")
