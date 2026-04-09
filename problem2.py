import cmath

def quadroot(r, s):
    disc = r**2 + 4*s
    raiz = cmath.sqrt(disc)
    x1 = (r + raiz) / 2
    x2 = (r - raiz) / 2
    return x1, x2


def bairstow(a, r, s, es=1e-6, maxit=100):
    n = len(a) - 1

    while n >= 3:
        iteraciones = 0

        while True:
            b = [0] * (n + 1)
            c = [0] * (n + 1)

            b[n] = a[n]
            b[n-1] = a[n-1] + r*b[n]

            c[n] = b[n]
            c[n-1] = b[n-1] + r*c[n]

            for i in range(n-2, -1, -1):
                b[i] = a[i] + r*b[i+1] + s*b[i+2]
                c[i] = b[i] + r*c[i+1] + s*c[i+2]

            det = c[2]*c[2] - c[3]*c[1]

            if abs(det) < 1e-14:
                r += 1
                s += 1
                continue

            dr = (-b[1]*c[2] + b[0]*c[3]) / det
            ds = (-b[0]*c[2] + b[1]*c[1]) / det

            r += dr
            s += ds

            iteraciones += 1

            if abs(dr) < es and abs(ds) < es:
                break

            if iteraciones > maxit:
                print("No converge")
                return

        # SOLO mostramos las 2 raíces
        x1, x2 = quadroot(r, s)

        print("Raíces:")
        print(f"x1 = {x1.real:.7f}")
        print(f"x2 = {x2.real:.7f}")

        return


# Polinomio equivalente:
# x^3 - 0.682162x^2 - 1.035276x

coef = [0, -1.035276, -0.682162, 1]

bairstow(coef, r=0.5, s=1.0)