"""U-004c.04. Site budget and scaling with the microscopic step."""

import math

import sympy as sp

G = 6.67430e-11
C = 299792458
M = 1.67262192595e-27
LP = 1.616255e-35
COMPTON = 2.10308910051e-16
RMS = 8.4075e-16
MU = 1.3271244e20
SUN_R = 6.957e8
SURFACES = {"Earth example": 9.8, "nominal solar": MU/SUN_R**2,
            "Sirius B": 1.018*MU/(.008098*SUN_R)**2}


def algebra():
    g, m, mass, r, c, h, pi, q, t = sp.symbols(
        "G m M r c h pi q T", positive=True)
    p = 2*pi*r/c
    n = c*p/h
    k = 4*pi*g*mass*p/(m*n*n*h**3)
    rho = k*k/(4*pi*g)
    identities = [
        k*h/c - 4*pi*g*mass/(m*c**3*p),
        rho*m*n*h**3-k*mass*h/c,
        (k*h/c).subs(mass, 2*t*p/c)-8*pi*g*t/(m*c**4),
        rho*4*pi*r**3/(3*mass)-4*g*mass*r/(3*m*m*c*c*h*h),
        (m*n*n*h**3/p).subs(h, 4*pi*g*mass/(q*m*c*c*p))-4*pi*g*mass/q,
    ]
    for expr in identities:
        if sp.simplify(expr) != 0:
            raise AssertionError(expr)
    print("algebraic count and storage identities", len(identities))


def near(x, y):
    if not math.isclose(x, y, rel_tol=2e-14):
        raise AssertionError((x, y))


def radii():
    for name, r in [("rms", RMS), ("reduced", COMPTON)]:
        p = 2*math.pi*r/C
        print(name, "period", p, "line tension N", M*C/(2*p))
        for m in [1, 8]:
            f = 4*math.pi*G*M/(m*C**3*p)
            k_lp = f*C/LP
            h_ball = math.sqrt(4*G*M*r/(3*m*m*C**2))
            print("marks", m, "response per step", f, "station factor", m/f,
                  "k at lp", k_lp, "N at lp", p*C/LP, "ball h/lp", h_ball/LP)
            for gravity in SURFACES.values():
                k = gravity/C
                q = 4*math.pi*G/k
                h = f*C/k
                n = p*C/h
                v = q*M*p
                print(" gravity", gravity, "k", k, "h upper", h,
                      "N lower", n, "single h upper", v**(1/3))
                near(m*n*n*h**3, v)
                near(q*M/(4*math.pi), G*M/k)
                near(k*h/C, f)
            for n in (4, 10**5, 10**18, 10**23):
                h = p*C/n
                k = f*C/h
                near(4*math.pi*G*M*p/k, m*n*n*h**3)
                near(k*k/(4*math.pi*G)*n*h**3/M, f/m)
            density = (f*C/h_ball)**2/(4*math.pi*G)
            near(density*(4*math.pi/3)*r**3, M)
    print("site-scale controls passed")


if __name__ == "__main__":
    algebra()
    radii()
