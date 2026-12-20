const {chromium}=require('playwright'),fs=require('fs');
(async()=>{
 const browser=await chromium.launch({channel:'msedge',headless:true});
 const page=await browser.newPage({viewport:{width:1600,height:900}});
 for(const k of fs.readdirSync('themes')){
 const m=JSON.parse(fs.readFileSync('themes/'+k+'/theme.json')),c=m.colors,en=k.endsWith('-en');
 const img=fs.readFileSync('themes/'+k+'/'+m.image).toString('base64');
 await page.setContent(`<style>
 body{margin:0;font:18px 'Segoe UI','Microsoft YaHei';color:${c.text};background:url(data:image/webp;base64,${img}) center/cover}
 aside{width:285px;background:${c.panelAlt}e6;backdrop-filter:blur(20px);height:100%;padding:40px 22px;box-sizing:border-box}
 h2{margin:0 12px 42px}p{padding:12px;margin:4px;border-radius:10px}small{color:${c.muted};display:block;margin:48px 16px 14px}
 article{position:absolute;left:335px;top:39%;padding:25px 32px;background:${c.background}ef;border-radius:15px;line-height:1.8}
 h1{margin:0;font-size:30px}b{color:${c.accent}}footer{position:absolute;bottom:38px;left:355px;right:70px;padding:23px 28px;background:${c.panel}f5;border:1px solid ${c.accent}88;border-radius:16px;color:${c.muted}}
 span{float:right;border-radius:50%;padding:4px 12px;color:${c.background};background:${c.accent};font-size:22px}
 </style><aside><h2>Codex</h2><p>＋　${en?'New thread':'新对话'}</p><p>⌕　 ${en?'Search':'搜索'}</p><small>${en?'Projects':'项目'}</small><p style="background:${c.panel}">▣　${en?'Sketchbook':'画册'}</p><p>　　${en?'Cover studies':'封面构图'}</p><p>　　${en?'Color notes':'配色笔记'}</p></aside>
 <article><h1>${en?'Work on':'继续制作'} <b>${en?'Sketchbook':'画册'}</b></h1>${m.tagline}</article>
 <footer>${en?'Ask Codex':'想做些什么？'}<br><br><span>↑</span>＋　 Codex</footer>`);
 await page.evaluate(()=>document.fonts.ready);
 await page.screenshot({path:'previews/'+k+'.jpg',quality:91});
 }
 await browser.close()
})()
