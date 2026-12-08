const fs=require('fs');const d=require('docx');
const [src,out]=process.argv.slice(2);
const lines=fs.readFileSync(src,'utf8').split('\n').filter(l=>l.trim()!=='');
function runs(t){return t.split(/(\*\*[^*]+\*\*|\*[^*]+\*)/).filter(Boolean).map(s=>s.startsWith('**')?new d.TextRun({text:s.slice(2,-2),bold:true}):s.startsWith('*')&&s.length>2?new d.TextRun({text:s.slice(1,-1),italics:true}):new d.TextRun(s));}
const ps=[];let sig=false;
for(let l of lines){
  if(l.trim()==='&nbsp;'){ps.push(new d.Paragraph({spacing:{before:1200}}));sig=true;continue;}
  if(l.startsWith('____')){ps.push(new d.Paragraph({children:[new d.TextRun('_______________________________')],spacing:{before:sig?600:0,after:0}}));continue;}
  const h=l.match(/^## (.*)$/);
  if(h){ps.push(new d.Paragraph({children:[new d.TextRun({text:h[1],bold:true,size:26,color:'1F3864'})],spacing:{before:280,after:140},keepNext:true,border:{bottom:{style:d.BorderStyle.SINGLE,size:4,color:'1F3864',space:2}}}));continue;}
  let indent;
  const m=l.match(/^\s*- (.*)$/);
  if(m){l='– '+m[1];indent={left:720,hanging:240};}
  else if(/^\d+\. /.test(l)) indent={left:360};
  const isHead=/^\*\*[A-ZÁÉÍÓÚÑ]+\.-/.test(l)||l.startsWith('**SEÑOR')||l.startsWith('**Juicio');
  ps.push(new d.Paragraph({children:runs(l),alignment:sig?d.AlignmentType.LEFT:d.AlignmentType.JUSTIFIED,
    spacing:sig?{after:0}:{after:200,line:360},indent,keepNext:isHead}));
}
const LOGO=process.env.LOGO;
let headers,footers;
if(LOGO){
  const blue='1F4FB0', gray='7F7F7F';
  headers={default:new d.Header({children:[new d.Paragraph({alignment:d.AlignmentType.CENTER,spacing:{after:120},children:[new d.ImageRun({type:'png',data:fs.readFileSync(LOGO),transformation:{width:200,height:91}})]})]})};
  footers={default:new d.Footer({children:[
    new d.Paragraph({alignment:d.AlignmentType.CENTER,border:{top:{style:d.BorderStyle.SINGLE,size:8,color:gray,space:4}},children:[new d.TextRun({text:'Tel: 0987804294  •  abg.tufino@outlook.com  •  fernandotufino@hotmail.com',size:18,color:blue})]}),
    new d.Paragraph({alignment:d.AlignmentType.CENTER,children:[new d.TextRun({children:['Página ',d.PageNumber.CURRENT,' de ',d.PageNumber.TOTAL_PAGES],size:18,color:gray})]})
  ]})};
}
const doc=new d.Document({styles:{default:{document:{run:{font:'Times New Roman',size:24}}}},
 sections:[{properties:{page:{size:{width:11906,height:16838},margin:{top:1418,bottom:1418,left:1701,right:1418,header:567,footer:567}}},headers,footers,children:ps}]});
d.Packer.toBuffer(doc).then(b=>fs.writeFileSync(out,b));
