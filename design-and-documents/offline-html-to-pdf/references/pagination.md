# Pagination + card pattern (copy and adapt)

```css
.pg{width:559px;height:794px;padding:28px 26px 40px;background:#fff;position:relative;overflow:hidden}
.pg .w{display:inline-block;width:50%;vertical-align:top;padding:0 3px}     /* 2 cards per row */
.pg .c{background:#f8fafc;border:1px solid #d9e2ec;border-right:4px solid #0f766e;border-radius:8px;padding:6px 9px;margin-bottom:6px}
.pg h2{color:#0f766e;border-bottom:2px solid #0f766e;margin:12px 3px 7px}
.pg .pn{position:absolute;bottom:14px;left:0;right:0;text-align:center;font-size:10px}
#pdfHolder{position:fixed;left:-10000px;top:0;direction:rtl}               /* off-screen, not display:none */
```

```js
function buildPages(holder){
 const LIM=718; let cur; const pages=[];              // LIM = page height - top/bottom padding - small safety
 const np=()=>{const p=document.createElement('div');p.className='pg';const i=document.createElement('div');p.appendChild(i);holder.appendChild(p);pages.push(p);cur=i};
 const add=(html,isHeading)=>{const e=document.createElement('div');e.innerHTML=html;const el=e.firstElementChild;if(isHeading)el.dataset.h=1;cur.appendChild(el);
  if(cur.offsetHeight>LIM){cur.removeChild(el);const last=cur.lastElementChild;let mv=null;
   if(last&&last.dataset.h){cur.removeChild(last);mv=last}   // keep heading with its first item
   np();if(mv)cur.appendChild(mv);cur.appendChild(el)}};
 np(); /* add(...) blocks here */
 pages.forEach((p,i)=>{const x=document.createElement('div');x.className='pn';x.textContent=(i+1);p.appendChild(x)});
 return pages;
}
// assemble
await document.fonts.ready;
const pdf=new window.jspdf.jsPDF({unit:'mm',format:'a5'});
for(let i=0;i<pages.length;i++){
  const c=await html2canvas(pages[i],{scale:3,backgroundColor:'#ffffff'});
  if(i)pdf.addPage(); pdf.addImage(c.toDataURL('image/jpeg',0.92),'JPEG',0,0,148,210);
}
const blob=pdf.output('blob');
```
Escape every user-entered string with a text-node round trip before putting it in `innerHTML`.
