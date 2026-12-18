function figure6() {
  const limit=200, M=26*200*199;
  function gcd(a,b) { while(b) [a,b]=[b,a%b]; return a; }
  function bit(p) { return p===2?16:p===3?1:p===5?2:p===7?4:p===11?8:0; }
  // J[k][mask] is the first length that k odd primes cannot cover.
  const J=Array.from({length:7},()=>[]);
  for(let k=0;k<=6;k++) for(let mask=0;mask<16;mask++) {
    const small=[3,5,7,11].filter(p=>mask&bit(p));
    if(small.length>k) continue;
    for(let r=1;r<=13;r++) {
      function cover(i,m) {
        if(i===small.length) {
          let unmarked=r;
          while(m) { m&=m-1; unmarked--; }
          return unmarked<=k-small.length;
        }
        const p=small[i];
        for(let u=0;u<p;u++) {
          let next=m;
          for(let t=u;t<r;t+=p) next|=1<<t;
          if(cover(i+1,next)) return true;
        }
        return false;
      }
      if(!cover(0,0)) { J[k][mask]=r; break; }
    }
    if(!J[k][mask]) throw Error("odd bound");
  }
  const omega=new Uint8Array(M), mask=new Uint8Array(M), rows=[];
  for(let p=2;p<M;p++) if(!omega[p]) {
    if(p<=97) rows.push([p,0,0,0]);
    for(let n=p;n<M;n+=p) { omega[n]++; mask[n]|=bit(p); }
  }
  function capacity(w,s) {
    const even=s>>4;
    return (1+even)*J[w-even][s&15];
  }
  const groups=Array.from({length:27},()=>[]);
  for(let n=1;n<M;n++) groups[capacity(omega[n],mask[n])].push(n);
  let pairs=0,sum=0;
  for(let b=4;b<=limit;b++) for(let a=3;a<b;a++) {
    if(gcd(a,b)!==1) continue;
    let inv=1;
    while(a*inv%b!==1) inv++;
    let g=0;
    for(let j=26;j>=1&&j*a*b>g;j--) {
      const list=groups[j];
      let lo=0,hi=list.length;
      while(lo<hi) {
        const mid=(lo+hi)>>1;
        if(list[mid]<j*a*b) lo=mid+1;
        else hi=mid;
      }
      for(let i=lo-1;i>=0&&list[i]>g;i--) {
        const n=list[i];
        let x=n*inv%b, y=(n-a*x)/b;
        while(y>=0&&gcd(x,y)!==1) { x+=b; y-=a; }
        if(y<0) { g=n; break; }
      }
    }
    if(!g) throw Error("missing maximum");
    pairs++; sum+=g;
    const factors=[];
    let x=g*inv%b, y=(g-a*x)/b;
    while(y>=0) { factors.push(gcd(x,y)); x+=b; y-=a; }
    for(const row of rows) {
      const p=row[0];
      if(g%p) continue;
      row[1]++;
      if(factors.some(z=>{while(z>1&&z%p===0) z/=p;return z===1;}))
        row[2]++;
      if(factors.length>=capacity(omega[g]-1,mask[g]&~bit(p))) row[3]++;
    }
  }
  return {pairs,sum,rows};
}
