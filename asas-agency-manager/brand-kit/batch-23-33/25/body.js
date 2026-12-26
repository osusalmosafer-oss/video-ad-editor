
const FLY=FLYJSON,NM=['جميرا','كونراد','حياة ريجنسي','أجنحة هيلتون','العنوان','ماريوت','دبل تري','هيلتون المؤتمرات'],TS=[2.95,4.05,5.15,6.25,7.55,8.65,9.75,10.85],END=12.0;
s=S[0];sc2(s,-1,2.75,1230);hide(words(s,1230,170,[['جبل',.35],['عمر',.6,B]]),2.7);hide(words(s,1455,130,[['من',.95],['فوق',1.15]]),2.7);
const PINS=NM.map((n,i)=>{const p=el(s,'t','left:0;top:0;width:0;height:0;z-index:'+(20-i));
const g=el(p,'t','left:-70px;top:-180px;width:140px;height:186px;transform-origin:70px 184px','<svg width="140" height="186" viewBox="0 0 120 160"><path d="M60 158C60 158 114 96 114 58A54 54 0 0 0 6 58C6 96 60 158 60 158Z" fill="#2884FF" stroke="#fff" stroke-width="8"/></svg><div style="position:absolute;left:0;top:26px;width:140px;text-align:center;font-size:78px;line-height:84px;font-weight:1000">'+(i+1)+'</div>');
an.push(t=>{const f=FLY[Math.min(FLY.length-1,Math.max(0,Math.round(t*60)))][i],a=TS[i]+.12,on=t>=a,back=t>END+.1+i*.09;const cur=on&&t<(TS[i+1]||END)-.28;const e=cl((t-a)/.16),z=eo((t-END)/.5);
p.style.transform=`translate(${f[0]}px,${f[1]}px)`;const o=t<END?(on?1-cl((t-((TS[i+1]||END)-.12))/.14):0):cl((t-END-.1-i*.08)/.1);g.style.opacity=o;const k=t<END?bk((t-a)/.3):bk((t-END-.1-i*.08)/.28);g.style.transform=`translateY(${t<END?-(1-e)*200:0}px) scale(${(t<END?1.25:.66)*(.6+.4*k)})`});
const w=el(s,'a',`top:1330px;font-size:${n.length>13?124:n.length>9?146:200}px;line-height:1.5;text-shadow:0 8px 40px rgba(5,10,35,.95),0 2px 10px rgba(5,10,35,.9)`,n);an.push(t=>{const a=TS[i]+.12,b=(TS[i+1]||END)-.16,k=eo((t-a)/.3);w.style.opacity=t<a?0:k*(1-cl((t-b)/.14));w.style.transform=`translateX(${(1-k)*260-eo((t-b)/.2)*(t>b)*260}px)`});return p});
{const d=el(s,'t','left:0;top:1130px;width:1080px;height:790px;background:linear-gradient(rgba(10,18,48,0),rgba(10,18,48,.72) 40%,rgba(10,18,48,.88))');s.prepend(d);an.push(t=>d.style.opacity=io((t-2.9)/.3)*(1-io((t-END+.1)/.3)));}
sc2(s,12.4,40,1390);words(s,1390,140,[['أي',12.9],['واحد',13.1,B]]);words(s,1590,140,[['اختيارك؟',13.4]]);
end(S[1],14.9,[['أرسل',15.05,B],['لنا',15.3]],[['تاريخ',15.55],['وصولك',15.85]]);
