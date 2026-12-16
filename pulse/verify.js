const html=require('fs').readFileSync('index.html','utf8')
for(const [,id] of html.matchAll(/ id=(\w+)/g)) global[id]={value:''}
eval(html.split('<script>')[1].split('</script>')[0]+`
console.log(stats(all,23),reason.textContent,alertTitle.textContent)
if(stats(all,23).v[0]!==15027.5252||ranked[0].k!=='岳阳')throw Error()
focusBtn.onclick();console.log(result.innerHTML)
for(let i=12;i<24;i++){month.value=i;draw();if(!ranked.every(x=>isFinite(x.s)))throw Error()}
`)
