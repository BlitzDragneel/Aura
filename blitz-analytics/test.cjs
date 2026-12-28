const assert=require('node:assert/strict')
const cells={cc:{value:'USD'},report:{querySelector:()=>({insertAdjacentHTML:(_,s)=>assert(!s.includes('NaN'))})}}
const document={getElementById:id=>cells[id]??={},querySelector:()=>({})}
eval(require('fs').readFileSync(__dirname+'/index.html','utf8').split('<script>')[1].split('</script>')[0])
for(const s of ['51.00','-5.00','60.0%','-31.00','26.00'])assert(cells.report.innerHTML.includes(s))
async function test(){
 cells.file.files=[{size:30,text:async()=>'Bets,-10,0\r\nBets,12,0'}]
 await cells.file.onchange()
 cells.net.checked=true
 cells.run.onclick()
 assert(cells.report.innerHTML.includes('Up 2.00'))
 cells.data.value='Bets,10,1'
 cells.run.onclick()
 assert.match(cells.err.textContent,/row 1/)
 cells.data.value='Bets,0,0'
 cells.run.onclick()
 assert.match(cells.report.innerHTML,/Break-even/)
}
test().catch(e=>{console.error(e);process.exitCode=1})
