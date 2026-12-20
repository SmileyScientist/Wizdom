(function(root){
const people={mira:{name:'Mira',trait:'Adventurous',likes:['float','bloom','mirror'],secret:'I have been practicing magic in the abandoned workshop.'},rowan:{name:'Rowan',trait:'Curious',likes:['echo','spark','mirror'],secret:'The lanterns are repeating a name from my research.'},baker:{name:'Baker',trait:'Protective',likes:['calm'],secret:'I once sealed a spell beneath the guild.'},guardian:{name:'Guardian',trait:'Patient',likes:['calm','bloom'],secret:'The missing page was only the beginning.'},herbalist:{name:'Herbalist',trait:'Observant',likes:['bloom','calm'],secret:'The forest remembers every spell.'}};
const templates=[
['mira','bakery','float','Pastry parade','Mira wants to float the bakery sign for a festival.','The baker is not amused.','The sign becomes a festival attraction.'],
['rowan','fountain','echo','Whispering storm','Rowan hears a voice beneath the fountain.','The voice grows louder.','The water whispers a forgotten name.'],
['herbalist','garden','bloom','Moon seeds','The herbalist found unfamiliar seeds.','The seeds scatter across the path.','A luminous flower opens.'],
['baker','bakery','echo','Talking sign','The baker suspects his sign is gossiping.','The sign announces his secret recipe.','The sign finally tells the truth.'],
['guardian','guild','echo','Forgotten song','The guardian recognizes a melody from the guild.','The melody wakes the lanterns.','A hidden verse reveals a clue.'],
['mira','lantern','float','Runaway light','Mira challenges you to lift a lantern.','The light races away.','The lantern dances above the path.'],
['rowan','garden','float','Sky seeds','Rowan wants to study floating seeds.','Seeds drift into the fountain.','The seeds form a strange pattern.'],
['herbalist','fountain','bloom','Water lilies','The fountain needs a little life.','Lilies spill over the rim.','The lilies reveal a silver mark.'],
['baker','guild','float','Loose tiles','The baker worries about the guild roof.','Tiles dance above the guild.','The tiles reveal an old inscription.'],
['guardian','lantern','echo','Lost voice','A lantern seems to remember someone.','The voice echoes across town.','A familiar name emerges.'],
['mira','garden','bloom','Flower prank','Mira wants an enormous flower.','Flowers surround Rowan.','The garden becomes a colorful surprise.'],
['rowan','bakery','mirror','Double trouble','Rowan wants to duplicate the sign.','Two signs argue over prices.','A reflection reveals a hidden mark.'],
['baker','bakery','calm','Quiet morning','The baker needs a break from magic.','The shop grows unexpectedly silent.','The bakery settles into peace.'],
['guardian','guild','spark','Starlight signal','The guardian wants to signal an old friend.','Sparks illuminate the whole village.','A distant light answers.'],
['herbalist','garden','calm','Restless roots','The herbalist asks you to soothe the roots.','The roots curl into a strange shape.','The garden becomes peaceful.']];
function init(s){if(!s.life)s.life={xp:0,turn:0,trust:{},memory:[],done:[],event:null,weather:'Clear',chapter:0,links:{},seen:[]};return s.life}
function level(l){return l.xp>=100?2:1}
function next(l,rng=Math.random){if(l.event)return l.event;let pool=templates.map((t,i)=>i).filter(i=>(level(l)>1||i<11)&&!l.done.includes(i));if(!pool.length){l.done=[];pool=templates.map((t,i)=>i).filter(i=>level(l)>1||i<11)}let i=pool[Math.floor(rng()*pool.length)];l.event={i,stage:0,mode:null};return l.event}
function resolve(l,mode){let e=l.event;if(!e)return null;let t=templates[e.i];l.trust[t[0]]=Math.max(-5,Math.min(5,(l.trust[t[0]]||0)+(mode==='help'?2:mode==='chaos'?-1:1)));l.memory.push({who:t[0],title:t[3],mode});l.done.push(e.i);if(!l.seen.includes(e.i)){l.seen.push(e.i);l.xp+=25}l.links[t[0]]=mode;l.event=null;l.chapter=Math.min(3,l.chapter+1);return t}
root.WizLife={people,templates,init,level,next,resolve};if(typeof module!=='undefined')module.exports=root.WizLife;
})(typeof globalThis!=='undefined'?globalThis:this);