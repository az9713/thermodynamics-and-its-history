# code/ch04/ep410_sympy.py -- the derivations of ch04/ep410.md (episode 4.10, Southern), checked with SymPy.
# Run from ROOT:  python -X utf8 code/ch04/ep410_sympy.py     It asserts and prints PASS.
import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


# Southern's symbols (Robison 1822 vol. II p. 164): W cold water, T its heat, w accession of water, t the heat of the warm water, x the sum.
W, w, t, T = sp.symbols("W w t T", positive=True)
# the chapter's symbols: M_c, w, t_c, t_m, delta = t_m - t_c, Sigma = L + T_steam
Mc, tc, tm, Ts, L = sp.symbols("M_c t_c t_m T_s L", positive=True)
x = sp.symbols("x")

# S1. the balance: the steam gives w (x - t); the water takes W (t - T)
bal = sp.Eq(w * (x - t), W * (t - T))
xs = sp.solve(bal, x)[0]
check(sp.simplify(xs - ((W + w) * t - W * T) / w) == 0, "S1 the balance w (x - t) = W (t - T) gives Southern's x = ((W + w) t - W T) / w")
check(sp.simplify(xs - (t + W * (t - T) / w)) == 0, "S1 the same as x = t + W (t - T) / w (the first of his two forms: col. 5 x col. 9 / col. 7 + col. 8)")
# the chapter form: Sigma = M_c delta / w + t_m with delta = t_m - t_c, M_c = W, t_m = t, t_c = T
Sigma = Mc * (tm - tc) / w + tm
check(sp.simplify(Sigma.subs({Mc: W, tm: t, tc: T}) - xs) == 0, "S1 the chapter's Sigma = M_c delta / w + t_m is Southern's x (M_c = W, t_m = t, t_c = T)")
# the latent heat: L = Sigma - T_s (the heat of the steam, in Southern's table columns 8 and 11)
check(sp.simplify(sp.solve(sp.Eq(L + Ts, Sigma), L)[0] - (Sigma - Ts)) == 0, "S1 L = Sigma - T_s")
# the form of (4.160): with T_s = 212, L + 212 = M_c delta / w + t_m
check(sp.simplify(sp.solve(sp.Eq(L + 212, Sigma), L)[0] + 212 - Sigma) == 0, "S1 with T_s = 212 the form is (4.160): L + 212 = M_c delta / w + t_m")

# S2. the allowance for the heat lost to the air: a is added to the heat of the warm water, t -> t + a (and so to t - T)
a = sp.symbols("a")
x_a = xs.subs(t, t + a)
check(sp.simplify(x_a - xs - a * (W + w) / w) == 0, "S2 adding a to t adds a (W + w) / w to the sum")
x_b = (t + a) + W * ((t - T) + a) / w          # a added to column V and to column VI, as the page does
check(sp.simplify(x_b - x_a) == 0, "S2 adding a to both t and t - T (columns V and VI) gives the same sum")

# S3. sensitivities
check(sp.simplify(sp.diff(xs, t) - (W + w) / w) == 0, "S3 dx/dt = (W + w) / w")
check(sp.simplify(sp.diff(xs, T) + W / w) == 0, "S3 dx/dT = - W / w")
dx_dw = sp.diff(t + W * (t - T) / w, w)
check(sp.simplify(dx_dw + (xs - t) / w) == 0, "S3 dx/dw at fixed t = - (x - t) / w")
check(sp.simplify(sp.diff(xs, W) - (t - T) / w) == 0, "S3 dx/dW = (t - T) / w")

# S4. Newton's law of cooling for the loss of the tin vessel (Southern's own premise: the loss follows the excess of heat over the air's)
th, th_air, k = sp.symbols("theta theta_a k", positive=True)
r80, r60 = sp.symbols("r_80 r_60", positive=True)      # rates of loss in degrees a minute at 80 and 60 F
sol = sp.solve([sp.Eq(r80, k * (80 - th_air)), sp.Eq(r60, k * (60 - th_air))], [k, th_air], dict=True)[0]
th_a = sp.simplify(sol[th_air])
check(sp.simplify(th_a - (60 * r80 - 80 * r60) / (r80 - r60)) == 0, "S4 the air heat that fits the two rates: theta_a = (60 r_80 - 80 r_60) / (r_80 - r_60)")
r65 = sp.simplify(sol[k] * (65 - th_a))
check(sp.simplify(r65 - (r80 * (65 - th_a) / (80 - th_a))) == 0, "S4 the rate at 65 F is r_80 (65 - theta_a) / (80 - theta_a)")

# S5. the two rules in the (T, L) plane
C, K, Tt = sp.symbols("C K T", positive=True)
Lw, Ls = C - Tt, K + 0 * Tt
Tstar = sp.solve(sp.Eq(Lw, Ls), Tt)[0]
check(sp.simplify(Tstar - (C - K)) == 0, "S5 Watt's rule L = C - T and Southern's L = K agree at T* = C - K")
check(sp.simplify((Lw - Ls) - (Tstar - Tt)) == 0, "S5 the difference of the two predictions is T* - T")
check(sp.diff(Lw, Tt) == -1 and sp.diff(Ls, Tt) == 0, "S5 slopes -1 and 0")

print("PASS (%d checks)" % N)
