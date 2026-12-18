function unique(w) {
  const m=4;
  const a=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>+(i===j)));
  for (const l of w) {
    const j=l.charCodeAt(0)-96;
    for(let i=0;i<j;i++) a[i][j]+=a[i][j-1];
  }
  let count=0;
  function rec(b) {
    let empty=true;
    loop:for(let j=1;j<=m;j++) {
      if(!b[j-1][j]) continue;
      empty=false;
      const c=b.slice();
      for(let i=j-1;i>=0;i--) {
        c[i]=b[i].slice();
        c[i][j]-=c[i][j-1];
        if(c[i][j]<0) continue loop;
      }
      for(let i=0;i<j;i++) for(let k=j+1;k<=m;k++)
        if(c[i][k]>c[i][j]*c[j][k]) continue loop;
      rec(c);
      if(count>1) return;
    }
    if(empty) count++;
  }
  rec(a);
  return count===1;
}
const dup=(w,...I)=>[...w].map((x,j)=>x.repeat(1+I.filter(i=>i===j).length)).join('');
let L=[...'abcd'], hits=[], tested=0;
for(let t=1;t<=13;t++){
  const next=[];
  for(const w of L){
    tested++;
    for(let i=0;i<t;i++) {
      if(unique(dup(w,i))) continue;
      const J=[];
      for(let j=0;j<t;j++) if(unique(dup(w,i,j))) J.push(j);
      if(J.length) hits.push([w,i,J]);
    }
    if(t<13) for(const c of 'abcd')
      if(Math.abs(w.charCodeAt(t-1)-c.charCodeAt(0))===1 && unique(w+c)) next.push(w+c);
  }
  L=next;
}
console.log(JSON.stringify([tested,hits]));
