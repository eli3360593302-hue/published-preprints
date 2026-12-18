from flint import arb, ctx

ctx.prec=120
a=arb.pi()/6
h=a.tan()

def mean(vertex):
    total=arb(0)
    for j in range(6):
        if not vertex and j==0:
            total+=h*h
            continue
        d=(2*j+int(vertex))*a
        c=2*(d/2).sin()**2
        b=d.sin()
        assert c>0
        def primitive(z):
            return (z*(z*z+c*c).sqrt()+c*c*(z/c).asinh())/2
        total+=primitive(h-b)-primitive(-h-b)
    return total/(12*h)

delta=mean(True)-mean(False)
assert delta>arb(106)/10**6 and delta<arb(107)/10**6
print(delta)
