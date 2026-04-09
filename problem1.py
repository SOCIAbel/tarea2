import cmath

def quadroot(r, s):
    disc = r**2 + 4*s
    raiz = cmath.sqrt(disc)
    x1 = (r + raiz) / 2
    x2 = (r - raiz) / 2
    return x1, x2

def bairstow_segundo_par(a, r=-1.0, s=-1.0, es=1.0, maxit=100):
    a = [complex(x) for x in a]
    n = len(a) - 1
    pares = []

    while n >= 3:
        ea1 = 100.0
        ea2 = 100.0
        it = 0

        while True:
            b = [0j] * (n + 1)
            c = [0j] * (n + 1)

            b[n] = a[n]
            b[n - 1] = a[n - 1] + r * b[n]

            c[n] = b[n]
            c[n - 1] = b[n - 1] + r * c[n]

            for i in range(n - 2, -1, -1):
                b[i] = a[i] + r * b[i + 1] + s * b[i + 2]
                c[i] = b[i] + r * c[i + 1] + s * c[i + 2]

            det = c[2] * c[2] - c[3] * c[1]

            if abs(det) < 1e-14:
                r += 1
                s += 1
                it += 1
                if it >= maxit:
                    print("No converge")
                    return
                continue

            dr = (-b[1] * c[2] + b[0] * c[3]) / det
            ds = (-b[0] * c[2] + b[1] * c[1]) / det

            r = r + dr
            s = s + ds

            if abs(r) > 1e-14:
                ea1 = abs(dr / r) * 100
            if abs(s) > 1e-14:
                ea2 = abs(ds / s) * 100

            it += 1

            if (ea1 <= es and ea2 <= es) or it >= maxit:
                break

        if it >= maxit and not (ea1 <= es and ea2 <= es):
            print("No converge")
            return

        x1, x2 = quadroot(r, s)
        pares.append((x1, x2))

        a = b[2:]
        n = n - 2

        r = -1.0
        s = -1.0

    if len(pares) >= 2:
        x1, x2 = pares[1]   # segundo par encontrado

        print("Raíces:")
        if abs(x1.imag) < 1e-10:
            print(f"x3 = {x1.real:.6f}")
        else:
            print(f"x3 = {x1.real:.6f} {'+' if x1.imag >= 0 else '-'} {abs(x1.imag):.6f}i")

        if abs(x2.imag) < 1e-10:
            print(f"x4 = {x2.real:.6f}")
        else:
            print(f"x4 = {x2.real:.6f} {'+' if x2.imag >= 0 else '-'} {abs(x2.imag):.6f}i")
    else:
        print("No se encontró un segundo par de raíces.")


coeficientes = [1.25, -3.875, 2.125, 2.75, -3.5, 1.0]

bairstow_segundo_par(coeficientes, r=-1.0, s=-1.0, es=1.0, maxit=100)