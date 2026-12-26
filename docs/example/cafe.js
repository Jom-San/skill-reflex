const $ = id => document.getElementById(id)
const locale = document.documentElement.lang
const n = ['en','th','zh-Hans'].indexOf(locale)
const t = (en,th,zh) => [en,th,zh][n]
const money = amount => new Intl.NumberFormat(locale,{style:'currency',currency:t('USD','THB','CNY'),minimumFractionDigits:n?0:2}).format(amount)
const shot = t(1,15,5)
const ice = t('Iced','เครื่องดื่มเย็น','冰饮')
const groups = [ice,t('Hot coffee','กาแฟร้อน','热咖啡'),t('More drinks','เครื่องดื่มอื่น ๆ','其他饮品'),t('Bakery','ขนมอบ','烘焙')]
const espresso = ['#562712',t('Espresso','เอสเพรสโซ่','浓缩咖啡')]
const milk = ['#fff2d7',t('Milk','นมสด','鲜奶')]
const matcha = ['#809e48',t('Matcha','มัทฉะ','抹茶')]
// Each price is an example for its locale. Layers run from the rim to the base.
const drinks = [
 [t('Thai espresso','เอสเย็น','泰式冰咖啡'),t(4.5,65,23),'#e9c598',
  [espresso,['#d5925c',t('Evap. milk','นมข้นจืด','淡奶')],['#ffe1ac',t('Sweet milk','นมข้นหวาน','炼乳')]],
  t('Bold espresso over two kinds of milk. Rich, creamy and sweet.','เอสเพรสโซ่เข้ม ๆ ราดบนนมข้นสองชนิด หอมมันและหวานนุ่ม','浓缩咖啡叠在两种奶上，口感浓厚香甜。')],
 [t('Orange coffee','อเมริกาโน่ส้ม','香橙美式'),t(5,75,25),'#f9c4a1',
  [espresso,['#fa9322',t('Orange juice','น้ำส้ม','橙汁')]],
  t('Bright citrus and a mellow coffee finish.','น้ำส้มสดชื่น ตัดกับรสขมปลายลิ้นของกาแฟ','橙香清爽，尾韵带一点咖啡的微苦。')],
 [t('Iced latte','ลาเต้เย็น','冰拿铁'),t(4.5,65,22),'#ebc5b9',[espresso,milk],
  t('Silky fresh milk softens the roast.','นมสดเนื้อนุ่มช่วยให้กาแฟคั่วหอมดื่มง่ายขึ้น','鲜奶柔和了烘焙的苦味，入口顺滑。')],
 [t('Oliang','โอเลี้ยง','泰式黑咖啡'),t(3,45,16),'#efcf8c',
  [['#3c1c10',t('Thai coffee','กาแฟโบราณ','泰式咖啡')],['#bf7b38',t('Syrup','น้ำเชื่อม','糖浆')]],
  t('Classic Thai black coffee served over ice.','กาแฟโบราณใส่น้ำเชื่อมเล็กน้อย เสิร์ฟบนน้ำแข็ง','经典泰式黑咖啡，加冰和少许糖浆。')],
 [t('Matcha shot','มัทฉะช็อต','抹茶浓缩'),t(5.5,85,28),'#c1d7ac',[espresso,matcha,milk],
  t('Grassy matcha, cool milk and a deep espresso finish.','มัทฉะหอมเขียว นมสดนุ่ม ๆ ปิดท้ายด้วยเอสเพรสโซ่เข้ม','抹茶的清香、鲜奶的柔滑和浓缩咖啡的醇厚。')],
 [t('Coconut coffee','กาแฟมะพร้าว','椰青咖啡'),t(5,75,26),'#b8d9d4',
  [espresso,['#e6edd9',t('Coconut water','น้ำมะพร้าว','椰子水')]],
  t('Light espresso with the natural sweetness of coconut water.','เอสเพรสโซ่กับน้ำมะพร้าวหวานอ่อน ๆ ดื่มแล้วสดชื่น','椰子水的清甜衬托出咖啡的香气。')]
]
const hot = [
 [t('Espresso','เอสเพรสโซ่','浓缩咖啡'),t(3,50,14)],
 [t('Americano','อเมริกาโน่','美式咖啡'),t(3.5,55,16)],
 [t('Cappuccino','คาปูชิโน่','卡布奇诺'),t(4,60,19)],
 [t('Macchiato','มัคคิอาโต','玛奇朵'),t(3.5,60,18)],
 [t('Cortado','คอร์ตาโด','科尔塔多'),t(4,65,20)],
 [t('Flat white','แฟลตไวต์','馥芮白'),t(4.5,70,23)],
 [t('Latte','ลาเต้','拿铁'),t(4.5,65,22)]
]
const other = [
 [t('Thai iced tea','ชาไทยเย็น','泰式冰奶茶'),t(4,55,18)],
 [t('Iced matcha latte','มัทฉะลาเต้เย็น','冰抹茶拿铁'),t(5,75,25)],
 [t('Iced cocoa','โกโก้เย็น','冰可可'),t(4,60,19)],
 [t('Hot chocolate','ช็อกโกแลตร้อน','热巧克力'),t(4,60,19)],
 [t('Chai latte','ชานมเครื่องเทศ','香料奶茶'),t(4.5,70,23)],
 [t('Pot of tea','ชาร้อนหนึ่งกา','一壶热茶'),t(5,90,29)]
]
const bakery = [
 [t('Butter croissant','ครัวซองต์เนยสด','黄油可颂'),t(3.5,70,16)],
 [t('Banana bread','เค้กกล้วยหอม','香蕉面包'),t(3,50,14)],
 [t('Cookie','คุกกี้','曲奇'),t(2.5,45,12)],
 [t('Toast and jam','ขนมปังปิ้งกับแยม','果酱吐司'),t(4,65,18)]
]

let current = drinks[0]
const reduce = matchMedia('(prefers-reduced-motion: reduce)')
function choose(i,animate=true) {
  current=drinks[i]
  const [name,price,background,layers,note]=current
  document.documentElement.style.setProperty('--sky',background)
  $('now').textContent=name
  $('note').textContent=note
  $('price').textContent=money(price)
  $('count').textContent='0'+(i+1)+' / 0'+drinks.length
  $('glassName').textContent=[name,...layers.map(x=>x[1])].join(' · ')
  const edges=layers.length===3?[99,215,344,442]:[99,229,442]
  const glass=$('liquid')
  glass.innerHTML=layers.map(([color],k)=>{
    const y=edges[k], bottom=edges[k+1]
    return '<path fill="'+color+'" d="M140 '+y+'q130 43 260 0V'+(bottom+1)+'q-130 43 -260 0Z"/>'
  }).join('')
  $('labels').innerHTML=layers.map(([,label],k)=>{
    const y=(edges[k]+edges[k+1])/2+9
    const right=k%2===0
    const x=right?355:185
    return '<g><path d="M'+x+' '+y+'h'+(right?59:-59)+'" stroke="#321c15" stroke-width="2"/><circle cx="'+x+'" cy="'+y+'" r="5" fill="white" stroke="#321c15" stroke-width="2"/><text x="'+(right?424:116)+'" y="'+(y+8)+'" text-anchor="'+(right?'start':'end')+'">'+label+'</text></g>'
  }).join('')
  for (const el of $('labels').querySelectorAll('text')) {
    const limit=Number(el.getAttribute('x'))>300?146:109
    if(el.getComputedTextLength()>limit) {
      el.setAttribute('textLength',limit)
      el.setAttribute('lengthAdjust','spacingAndGlyphs')
    }
  }
  for(const [j,b] of [...$('choices').children].entries()) b.setAttribute('aria-pressed',i===j)
  if (animate && !reduce.matches && glass.animate) {
    glass.animate([{transform:'translateY(65px)',opacity:.1},{transform:'translateY(-5px)',offset:.8},{transform:'translateY(0)',opacity:1}],{duration:440,easing:'ease-out'})
    $('cubes').animate([{transform:'translateY(16px)'},{transform:'translateY(-5px)'},{transform:'translateY(0)'}],{duration:510,easing:'ease-out'})
  }
}

let selected
const statusText=t('Preview only. No order is sent.','ร้านตัวอย่าง ไม่มีการส่งออร์เดอร์','仅供预览，不会下单。')
const sum=$('summary')
function update(){
  const lines=[selected[0]]
  if (!$('sweet').parentElement.hidden) lines.push(t('Sweetness ','ความหวาน ','甜度 ')+document.querySelector('#sweet :checked').value)
  if ($('extra').checked) lines.push(t('Extra shot','เพิ่มช็อต','加一份浓缩'))
  if ($('layered').checked) lines.push(t('Keep layers separate','ไม่ต้องคน','保留分层'))
  sum.textContent=lines.join(' · ')+'\n'+t('Total ','รวม ','合计 ')+money(selected[1]+($('extra').checked?shot:0))
  $('status').textContent=statusText
}
function order(item){
  selected=item
  $('drink').textContent=item[0]
  $('ingredients').textContent=item[3]?item[3].map(x=>x[1]).join(' · '):money(item[1])
  $('extra').checked=$('layered').checked=false
  $('sweet').lastElementChild.firstElementChild.checked=true
  $('shotRow').hidden=!drinks.includes(item)&&!hot.includes(item)
  $('sweet').parentElement.hidden=bakery.includes(item)
  $('layerRow').hidden=!drinks.includes(item)
  update()
  $('order').showModal()
}
$('surcharge').textContent='+'+money(shot)
$('order').onchange=update
$('custom').onclick=()=>order(current)
$('copy').onclick=async()=>{
  const value=sum.textContent
  try {
    await navigator.clipboard.writeText(value)
    if (sum.textContent===value) $('status').textContent=t('Copied. No order sent.','คัดลอกแล้ว ไม่มีการส่งออร์เดอร์','已复制，未下单。')
  } catch {
    const range=document.createRange()
    range.selectNodeContents(sum)
    const sel=getSelection()
    sel.removeAllRanges()
    sel.addRange(range)
    $('status').textContent=t('Select the text above and copy it.','เลือกข้อความด้านบนแล้วกดคัดลอก','请选中上方文字并复制。')
  }
}
for(const [i,item] of drinks.entries()){
  const button=document.createElement('button')
  button.textContent=item[0]
  button.style.setProperty('--swatch',item[2])
  button.onclick=()=>choose(i)
  $('choices').append(button)
}
for(const [i,group] of [drinks,hot,other,bakery].entries()){
  const div=document.createElement('div')
  const heading=document.createElement('h3')
  heading.textContent=groups[i]
  div.append(heading)
  for(const item of group){
    const b=document.createElement('button')
    b.setAttribute('aria-haspopup','dialog')
    const price=document.createElement('span')
    price.textContent=money(item[1])
    b.append(item[0],price)
    b.onclick=()=>order(item)
    div.append(b)
  }
  $('items').append(div)
}
choose(0,false)
document.fonts.ready.then(()=>choose(drinks.indexOf(current),false))
