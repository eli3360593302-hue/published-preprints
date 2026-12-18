from flint import arb, ctx

ctx.prec = 128
n = 4096
d = arb(2).sqrt()
pi = arb.pi()
step = (1 / (1 + d)).asin() / n
total = arb(0)
for j in range(1, n):
    theta = j * step
    s = theta.sin()
    q = theta.cos()
    h = ((1 - (1 + d) * s) * (1 + (1 - d) * s)).sqrt()
    total += (1 - d * s) * h.atan() - s*s/q * (q*h/(s*(1+h*h).sqrt())).asinh()
right = pi/2 + d/2 + 2*step*total/pi
left = right + step/2
assert right > arb("2.37368")
assert left < arb("2.37374")
