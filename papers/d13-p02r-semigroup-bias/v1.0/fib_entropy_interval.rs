//! Directed-binary64 certificate for Fibonacci.
use std::fmt::{self, Display};
use std::fs::File;
use std::io::Write;
use std::ops::{Add, Div, Mul, Neg, Sub};
use std::sync::OnceLock;

#[derive(Clone, Copy)]
struct Bound { lo: f64, hi: f64 }

impl Bound {
    fn of(x: f64) -> Self { Self { lo: x, hi: x } }
    fn new(lo: f64, hi: f64) -> Self {
        assert!(lo.is_finite() && hi.is_finite() && lo <= hi);
        Self { lo, hi }
    }
    fn hull(lo: f64, hi: f64) -> Self {
        Self { lo: lo.next_down(), hi: hi.next_up() }
    }
    fn square(self) -> Self {
        let a = self.lo * self.lo;
        let b = self.hi * self.hi;
        let lo = if self.lo <= 0.0 && self.hi >= 0.0 { 0.0 } else { a.min(b).next_down() };
        Self { lo, hi: a.max(b).next_up() }
    }
    fn pow(self, n: usize) -> Self {
        let mut out = Self::of(1.0);
        for _ in 0..n { out = out * self; }
        out
    }
    fn ln(self) -> Self {
        assert!(self.lo > 0.0);
        Self::new(log_endpoint(self.lo).lo, log_endpoint(self.hi).hi)
    }
}
impl Display for Bound {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "[{:.17e},{:.17e}]", self.lo, self.hi)
    }
}
impl Add for Bound {
    type Output = Self;
    fn add(self, rhs: Self) -> Self { Self::hull(self.lo + rhs.lo, self.hi + rhs.hi) }
}
impl Sub for Bound {
    type Output = Self;
    fn sub(self, rhs: Self) -> Self { Self::hull(self.lo - rhs.hi, self.hi - rhs.lo) }
}
impl Neg for Bound {
    type Output = Self;
    fn neg(self) -> Self { Self::new(-self.hi, -self.lo) }
}
impl Mul for Bound {
    type Output = Self;
    fn mul(self, rhs: Self) -> Self {
        if self.lo >= 0.0 && rhs.lo >= 0.0 {
            return Self::hull(self.lo * rhs.lo, self.hi * rhs.hi);
        }
        let a = self.lo * rhs.lo;
        let b = self.lo * rhs.hi;
        let c = self.hi * rhs.lo;
        let d = self.hi * rhs.hi;
        Self::hull(a.min(b).min(c).min(d), a.max(b).max(c).max(d))
    }
}
impl Div for Bound {
    type Output = Self;
    fn div(self, rhs: Self) -> Self {
        assert!(rhs.lo > 0.0 || rhs.hi < 0.0, "division by zero in interval {rhs}");
        self * Self::hull(1.0 / rhs.hi, 1.0 / rhs.lo)
    }
}

fn log_reduced(x: Bound, terms: usize) -> Bound {
    let one = Bound::of(1.0);
    let two = Bound::of(2.0);
    let z = (x - one) / (x + one);
    let z2 = z.square();
    let mut a = z;
    let mut sum = Bound::of(0.0);
    for i in 0..terms {
        sum = sum + a / Bound::of((2 * i + 1) as f64);
        a = a * z2;
    }
    let bound = Bound::of(a.lo.abs().max(a.hi.abs()));
    let tail = two * bound / (Bound::of((2 * terms + 1) as f64) * (one - z2));
    two * sum + Bound::new(-tail.hi, tail.hi)
}

struct Logs { ln2: Bound, centers: [Bound; 128] }
static LOGS: OnceLock<Logs> = OnceLock::new();

fn log_endpoint(x: f64) -> Bound {
    assert!(x.is_normal() && x > 0.0);
    let logs = LOGS.get_or_init(|| Logs {
        ln2: log_reduced(Bound::of(2.0), 25),
        centers: std::array::from_fn(|j| log_reduced(Bound::of(1.0 + j as f64 / 128.0), 25)),
    });
    let bits = x.to_bits();
    let exponent = ((bits >> 52) & 2047) as i32 - 1023;
    let mantissa_bits = bits & ((1_u64 << 52) - 1);
    let index = (mantissa_bits >> 45) as usize;
    let mantissa = f64::from_bits((1023_u64 << 52) | mantissa_bits);
    let center = 1.0 + index as f64 / 128.0;
    let ratio = Bound::of(mantissa) / Bound::of(center);
    log_reduced(ratio, 4) + logs.centers[index] + Bound::of(exponent as f64) * logs.ln2
}

#[derive(Clone, Copy)]
struct Jet<const ORDER: usize> { v: Bound, d: Bound, dd: Bound }

impl<const ORDER: usize> Jet<ORDER> {
    fn of(x: f64) -> Self {
        Self { v: Bound::of(x), d: Bound::of(0.0), dd: Bound::of(0.0) }
    }
    fn inv(self) -> Self {
        let r = Bound::of(1.0) / self.v;
        let d = -(r.square() * self.d);
        let dd = if ORDER == 2 {
            Bound::of(2.0) * r.pow(3) * self.d.square() - r.square() * self.dd
        } else { Bound::of(0.0) };
        Self { v: r, d, dd }
    }
}
impl<const ORDER: usize> Add for Jet<ORDER> {
    type Output = Self;
    fn add(self, rhs: Self) -> Self {
        Self { v: self.v + rhs.v, d: self.d + rhs.d,
               dd: if ORDER == 2 { self.dd + rhs.dd } else { Bound::of(0.0) } }
    }
}
impl<const ORDER: usize> Mul for Jet<ORDER> {
    type Output = Self;
    fn mul(self, rhs: Self) -> Self {
        let dd = if ORDER == 2 {
            self.dd * rhs.v + Bound::of(2.0) * self.d * rhs.d + self.v * rhs.dd
        } else { Bound::of(0.0) };
        Self { v: self.v * rhs.v, d: self.d * rhs.v + self.v * rhs.d, dd }
    }
}

fn entropy<const ORDER: usize>(a: Jet<ORDER>, b: Jet<ORDER>) -> Jet<ORDER> {
    // Perspective entropy, with cancellation preserved in its derivatives.
    let one = Bound::of(1.0);
    let log_a = (one + b.v / a.v).ln();
    let log_b = (one + a.v / b.v).ln();
    let dd = if ORDER == 2 {
        let cross = a.d * b.v - b.d * a.v;
        a.dd * log_a + b.dd * log_b - cross.square() / (a.v * b.v * (a.v + b.v))
    } else { Bound::of(0.0) };
    Jet { v: a.v * log_a + b.v * log_b, d: a.d * log_a + b.d * log_b, dd }
}

#[derive(Clone, Copy)]
struct Node<const O: usize> { a: Jet<O>, b: Jet<O>, c: Jet<O>, d: Jet<O> }

#[derive(Clone, Copy)]
struct Params<const O: usize> { p: Jet<O>, q: Jet<O>, s: Jet<O>, c: Jet<O>, p2: Jet<O>, q2: Jet<O> }

fn block_entropy<const O: usize>(a: Jet<O>, b: Jet<O>, x: Params<O>) -> Jet<O> {
    let mass = a + b;
    entropy(mass * x.q2 + x.s * a, mass * x.p2 + x.s * b)
}

fn sum_terms<const O: usize>(v: Node<O>, x: Params<O>, remaining: usize, sums: &mut [Jet<O>; 3]) {
    if remaining == 0 {
        sums[1] = sums[1] + block_entropy(v.a, v.b, x);
        sums[2] = sums[2] + block_entropy(v.c, v.d, x);
        return;
    }
    sums[0] = sums[0] + block_entropy(x.p * v.a + x.q * v.c, x.p * v.b + x.q * v.d, x);
    let m0 = v.a + v.b;
    let m1 = v.c + v.d;
    sum_terms(
        Node { a: v.a * x.s, b: m0 * x.q2, c: v.c * x.s, d: m1 * x.q2 },
        x, remaining - 1, sums,
    );
    sum_terms(
        Node { a: m0 * x.p2, b: v.b * x.s, c: m1 * x.p2, d: v.d * x.s },
        x, remaining - 1, sums,
    );
}

fn approximate<const O: usize>(p: Bound, depth: usize) -> Jet<O> {
    let one = Bound::of(1.0);
    let q = one - p;
    let s = p * q;
    let c = one - s;
    let ds = s * (q - p);
    let ps = Jet { v: p, d: s, dd: ds };
    let qs = Jet { v: q, d: -s, dd: -ds };
    let dds = s * (q - p).square() - Bound::of(2.0) * s.square();
    let ss = Jet { v: s, d: ds, dd: dds };
    let cs = Jet { v: c, d: -ds, dd: -dds };
    let x = Params { p: ps, q: qs, s: ss, c: cs, p2: ps * ps, q2: qs * qs };
    let nil = Jet::of(0.0);
    let unit = Jet::of(1.0);
    let mut sums = [nil; 3];
    sum_terms(Node { a: unit, b: nil, c: nil, d: unit }, x, depth, &mut sums);
    let numerator = entropy(ss, cs) + ss * sums[0]
        + (x.p2 * (unit + qs) * sums[1] + x.q2 * (unit + ps) * sums[2]) * x.c.inv();
    numerator * (ss + Jet::of(2.0)).inv()
}

const BLOCK_SIZES: [usize;5] = [2,3,4,6,8];

fn determinant_bounds(p: Bound, size: usize) -> (Bound, Bound) {
    let q = Bound::of(1.0) - p;
    let s = p*q;
    let p2 = p.square();
    let q2 = q.square();
    let mut words = vec![[Bound::of(1.0), Bound::of(0.0), Bound::of(0.0), Bound::of(1.0), Bound::of(1.0)]];
    for _ in 0..size {
        let mut next = Vec::with_capacity(words.len() * 2);
        for [a,b,c,d,det] in words {
            next.push([a*s,(a+b)*q2,c*s,(c+d)*q2,det*s*q2]);
            next.push([(a+b)*p2,b*s,(c+d)*p2,d*s,det*s*p2]);
        }
        words = next;
    }
    let mut sum1 = Bound::of(0.0);
    let mut sum2 = Bound::of(0.0);
    for [a,b,c,d,det] in words {
        let first = a+b;
        let second = c+d;
        let m = Bound::new(first.lo.min(second.lo), first.hi.min(second.hi));
        sum1 = sum1 + det/m;
        sum2 = sum2 + det.square()/m.pow(3);
    }
    (sum1,sum2)
}

fn tail(p: Bound, m: usize, order: usize, dets: &[(Bound, Bound); 5]) -> f64 {
    let q = Bound::of(1.0)-p;
    let s = p*q;
    let c = Bound::of(1.0)-s;
    let span = Bound::of((2*m+3) as f64);
    let mut delta = (Bound::of(2.0)*s).pow(m).hi;
    for (i, block) in BLOCK_SIZES.into_iter().enumerate() {
        let (s1, s2) = dets[i];
        if block <= m {
            let rem = m%block;
            let first = s1.pow(m/block) * (Bound::of(2.0)*s).pow(rem);
            let second = s2.pow(m/block) * (Bound::of(1.0)-Bound::of(2.0)*s).pow(rem);
            delta = delta.min(first.hi).min(second.hi);
        }
    }
    let cost = if order == 1 {
        Bound::of(24.0) * (Bound::of(2.0)*c/s.square() + span/s)
    } else {
        Bound::of(784.0) * (
            Bound::of(4.0)*c*(Bound::of(1.0)+c)/s.pow(3)
            + Bound::of(4.0)*span*c/s.square() + span.square()/s
        )
    };
    (s*c*Bound::of(delta)*cost/(Bound::of(8.0)*(s+Bound::of(2.0)))).hi
}

fn certify_box(p: Bound, order: usize) -> Option<(usize, f64)> {
    let dets = std::array::from_fn(|j| determinant_bounds(p, BLOCK_SIZES[j]));
    let target = if order == 1 { 0.008 } else { 0.016 };
    for m in [4,8,12,16] {
        let eps = tail(p,m,order,&dets);
        if eps > target { continue; }
        let margin = if order == 1 {
            (approximate::<1>(p,m).d - Bound::of(eps)).lo
        } else {
            (-approximate::<2>(p,m).dd - Bound::of(eps)).lo
        };
        if margin > 0.0 { return Some((m,margin)); }
        // Avoid enumerating greater depths when the parameter interval is wide.
        if eps < target / 8.0 { break; }
    }
    None
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let mode = args.get(1).map(String::as_str).unwrap_or("");
    if mode == "probe" {
        let lo = args[2].parse::<f64>().unwrap();
        let hi = args[3].parse::<f64>().unwrap();
        let order = args[4].parse::<usize>().unwrap();
        let p=Bound::new(lo,hi);
        let dets=std::array::from_fn(|j| determinant_bounds(p,BLOCK_SIZES[j]));
        for m in [4,8,12,16] {
            let eps=tail(p,m,order,&dets);
            if order==1 { println!("{m} {eps:.14e} {}",approximate::<1>(p,m).d); }
            else { println!("{m} {eps:.14e} {}",approximate::<2>(p,m).dd); }
        }
        return;
    }
    let (lo,hi,order) = match mode {
        "slope" => (1./128., 13./32., 1),
        "curvature" => (13./32., 0.5, 2),
        _ => panic!("mode must be slope or curvature"),
    };
    let output = format!("fib_entropy_{mode}.csv");
    let mut rows = File::create(&output).unwrap();
    writeln!(rows,"lo,hi,order,truncation,strict_margin").unwrap();
    let mut todo=vec![(lo,hi,0)];
    let mut certificates=0;
    let mut minmargin=f64::INFINITY;
    let mut levels=0;
    while let Some((lo,hi,level))=todo.pop() {
        if let Some((m,margin))=certify_box(Bound::new(lo,hi),order) {
            certificates+=1;
            minmargin=minmargin.min(margin);
            levels=levels.max(level);
            writeln!(rows,"{lo:.17e},{hi:.17e},{order},{m},{margin:.17e}").unwrap();
        } else {
            assert!(level<20, "unresolved box {lo:.17e} {hi:.17e}");
            let middle=(lo+hi)/2.0;
            todo.push((middle,hi,level+1));
            todo.push((lo,middle,level+1));
        }
    }
    rows.sync_all().unwrap();
    println!("FIB ENTROPY CERTIFIED mode={mode} order={order} leaves={certificates} maxdepth={levels} min_margin={minmargin:.17e}");
}
