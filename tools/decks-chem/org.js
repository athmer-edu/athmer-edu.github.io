/* مساعدات مشتركة للوحدة الرابعة: صيغ بنائية لسلاسل غير متفرعة. db: رقم ذرة الكربون التي تبدأ منها رابطة ثنائية (1 = بين C1 وC2) */
const ALK=(n,o={})=>{const g=o.gap||74,W=n*g+60,H=210,cy=105,db=o.db||0;let s=`<svg viewBox="0 0 ${W} ${H}" style="width:100%;height:auto;max-height:${o.mh||260}px" xmlns="http://www.w3.org/2000/svg" direction="ltr"><rect width="${W}" height="${H}" rx="16" fill="#f7f4ec"/>`;
  const L=(x1,y1,x2,y2)=>`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="#444" stroke-width="3"/>`;
  const T=(x,y,t,c,r)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/><text x="${x}" y="${y+7}" text-anchor="middle" font-size="${r>16?22:19}" font-weight="800" fill="${c=='#3b4a54'?'#fff':'#4a3300'}">${t}</text>`;
  const X=i=>40+g/2+i*g;
  for(let i=0;i<n;i++){const x=X(i);
    if(i>0){s+=L(X(i-1),cy-(db==i?4:0),x,cy-(db==i?4:0));if(db==i)s+=L(X(i-1),cy+4,x,cy+4)}
    const hu=!(db&&(i==db-1||i==db)&&false);
    const nH=(db&&(i==db-1||i==db))?1:2;
    if(nH==2){s+=L(x,cy,x,cy-48)+T(x,cy-58,'H','#e9c46a',15)}else{s+=L(x,cy,x,cy-48)+T(x,cy-58,'H','#e9c46a',15)}
    if(nH==2)s+=L(x,cy,x,cy+48)+T(x,cy+58,'H','#e9c46a',15);
    if(i==0)s+=L(x,cy,x-36,cy)+T(x-48,cy,'H','#e9c46a',15);
    if(i==n-1)s+=L(x,cy,x+36,cy)+T(x+48,cy,'H','#e9c46a',15);}
  for(let i=0;i<n;i++)s+=T(X(i),cy,'C','#3b4a54',21);
  return s+'</svg>'};
