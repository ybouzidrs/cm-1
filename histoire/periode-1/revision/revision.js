// Programme de la page de révision « Le temps des rois ».
// Écrit sans syntaxe récente pour fonctionner aussi sur les anciens iPad (Safari 15).
// Tout est enfermé dans une fonction (et non un simple bloc) : les anciens Safari ne retrouvaient pas les variables d’un bloc.
(function(){
"use strict";
const EV=[
 {y:476,t:"Chute de l’Empire romain d’Occident",d:"C’est le début du Moyen Âge."},
 {y:481,t:"Clovis devient roi des Francs",d:"Il a 15 ans. Son royaume est petit, au nord de la Gaule."},
 {y:486,t:"Victoire sur Syagrius",d:"Clovis conquiert le royaume de Syagrius. C’est l’épisode du vase de Soissons."},
 {y:496,t:"Tolbiac et le baptême",d:"Clovis bat les Alamans à Tolbiac, puis il est baptisé à Reims par l’évêque Rémi."},
 {y:511,t:"Mort de Clovis",d:"Ses 4 fils se partagent le royaume. La capitale était Paris."},
 {y:630,t:"Règne de Dagobert",d:"Vers 630, Dagobert est l’un des rois mérovingiens les plus brillants, aidé de saint Éloi."},
 {y:751,t:"Pépin le Bref devient roi",d:"Le maire du palais remplace le dernier roi mérovingien : début des Carolingiens."},
 {y:768,t:"Charlemagne roi des Francs",d:"Il succède à son père, Pépin le Bref."},
 {y:800,t:"Charlemagne empereur",d:"Le 25 décembre 800, à Rome, le pape Léon III le couronne empereur."},
 {y:814,t:"Mort de Charlemagne",d:"Il meurt le 28 janvier 814 à Aix-la-Chapelle. Son fils Louis le Pieux lui succède."},
 {y:843,t:"Traité de Verdun",d:"L’empire est partagé entre les trois fils de Louis le Pieux."},
 {y:885,t:"Siège de Paris par les Vikings",d:"Le comte Eudes défend la ville avec succès."},
 {y:987,t:"Hugues Capet roi de France",d:"Fin des Carolingiens, début des Capétiens."}
];
const pos=y=>(y-476)/(987-476)*100;

const Q={
 clovis:[
  ["En quelle année Clovis devient-il roi des Francs ?",["476","481","511"],1,"En 481, à 15 ans."],
  ["Quel peuple Clovis ne conquiert-il pas ?",["les Wisigoths","les Burgondes","le royaume de Syagrius"],1,"Sa femme Clotilde est une princesse burgonde."],
  ["Que montre l’histoire du vase de Soissons ?",["Clovis aime les vases","Clovis veut être obéi de tous","Clovis a peur de ses soldats"],1,"Il tue le soldat qui lui avait désobéi."],
  ["Qui baptise Clovis à Reims ?",["le pape Léon III","l’évêque Rémi","saint Éloi"],1,"Rémi est l’évêque de Reims."],
  ["Pendant quelle bataille Clovis promet-il de devenir chrétien ?",["Tolbiac","Soissons","Verdun"],0,"À Tolbiac, contre les Alamans."],
  ["Quelle est la capitale de Clovis en 511 ?",["Reims","Aix-la-Chapelle","Paris"],2,"Paris."]
 ],
 merov:[
  ["Que dit la loi salique ?",["Les filles ne peuvent pas hériter de la terre","Le roi doit être baptisé","Les comtes lèvent les impôts"],0,"C’est une loi des Francs."],
  ["Le prix du sang, c’est…",["un impôt pour l’armée","une amende à payer après un crime","le prix d’un cheval"],1,"Le prix dépend de l’importance de la victime."],
  ["Qui est le conseiller de Dagobert ?",["saint Éloi","Eudes","Rémi"],0,"Saint Éloi."],
  ["Qui gouverne à la place des « rois fainéants » ?",["les évêques","les maires du palais","les missi dominici"],1,"Les chefs de la cour, les maires du palais."]
 ],
 charl:[
  ["Qui est le père de Charlemagne ?",["Clovis","Pépin le Bref","Louis le Pieux"],1,"Pépin le Bref, le premier roi carolingien."],
  ["Où Charlemagne est-il couronné empereur en 800 ?",["à Rome","à Reims","à Aix-la-Chapelle"],0,"À Rome, le 25 décembre 800."],
  ["Qui le couronne empereur ?",["l’évêque Rémi","le pape Léon III","Eginhard"],1,"Le pape Léon III."],
  ["Quelle est la capitale de Charlemagne ?",["Paris","Verdun","Aix-la-Chapelle"],2,"Aix-la-Chapelle, où il est aussi enterré."],
  ["Qui contrôle les comtes ?",["les missi dominici","les Saxons","les maires du palais"],0,"Les « envoyés du maître », qui voyagent par deux."],
  ["Qui a écrit la Vie de Charlemagne ?",["Grégoire de Tours","Eginhard","Hugues Capet"],1,"Eginhard, qui vivait à sa cour."]
 ],
 fin:[
  ["Qui succède à Charlemagne en 814 ?",["Louis le Pieux","Charles le Chauve","Lothaire"],0,"Son fils Louis le Pieux."],
  ["Que se passe-t-il en 843 ?",["le baptême de Clovis","le traité de Verdun","le siège de Paris"],1,"L’empire est partagé en trois."],
  ["Qui reçoit la Francie occidentale, la future France ?",["Lothaire","Louis le Germanique","Charles le Chauve"],2,"Charles le Chauve."],
  ["D’où viennent les Vikings ?",["du nord","du sud","de l’est"],0,"De Suède, de Norvège et du Danemark."],
  ["Pourquoi les envahisseurs viennent-ils ?",["pour conquérir des terres","pour piller","pour faire du commerce"],1,"Ils pillent puis repartent."],
  ["Qui devient roi en 987 ?",["Eudes","Hugues Capet","Charles le Gros"],1,"Début des Capétiens."]
 ],
 calc:[
  ["Clovis est roi de 481 à 511. Combien de temps règne-t-il ?",["20 ans","30 ans","40 ans"],1,"511 − 481 = 30 ans."],
  ["En quel siècle a lieu le baptême de Clovis (496) ?",["IV<sup>e</sup> siècle","V<sup>e</sup> siècle","VI<sup>e</sup> siècle"],1,"496 est entre 401 et 500 : V<sup>e</sup> siècle."],
  ["En quel siècle a lieu le traité de Verdun (843) ?",["VIII<sup>e</sup> siècle","IX<sup>e</sup> siècle","X<sup>e</sup> siècle"],1,"843 est entre 801 et 900 : IX<sup>e</sup> siècle."],
  ["Combien d’années séparent le couronnement de Charlemagne (800) du traité de Verdun (843) ?",["33 ans","43 ans","53 ans"],1,"843 − 800 = 43 ans."],
  ["Un homme blesse gravement 3 personnes. Combien doit-il payer (30 sous d’or par blessure) ?",["60 sous d’or","90 sous d’or","600 sous d’or"],1,"3 × 30 = 90 sous d’or."]
 ]
};
const QID=k=>Q[k].map((_,i)=>k+i);

const TR=[
 {id:"t1",title:"Clovis",parts:["En ",["481","476","800"],", Clovis devient roi des ",["Francs","Romains","Vikings"],". Il conquiert presque toute la ",["Gaule","Italie","Espagne"],". Après la bataille de ",["Tolbiac","Verdun","Soissons"],", il est baptisé à ",["Reims","Rome","Paris"]," par l’évêque Rémi. Il fonde la dynastie des ",["Mérovingiens","Carolingiens","Capétiens"],"."]},
 {id:"t2",title:"Charlemagne",parts:["Charlemagne est le fils de ",["Pépin le Bref","Clovis","Dagobert"],". Le 25 décembre ",["800","814","843"],", le pape le couronne ",["empereur","évêque","comte"]," à Rome. Dans chaque région, un ",["comte","missi dominici","pape"]," rend la justice. Les ",["missi dominici","Vikings","maires du palais"]," vérifient son travail. La dynastie de Charlemagne s’appelle les ",["Carolingiens","Mérovingiens","Capétiens"],"."]},
 {id:"t3",title:"La fin de l’empire",parts:["À la mort de Charlemagne, son fils ",["Louis le Pieux","Lothaire","Eudes"]," devient empereur. En 843, par le traité de ",["Verdun","Tolbiac","Reims"],", l’empire est partagé en ",["trois","deux","quatre"],". Les ",["Vikings","Burgondes","Francs"]," arrivent du nord sur des drakkars. En 885, le comte ",["Eudes","Rémi","Pépin"]," défend Paris. En 987, ",["Hugues Capet","Charlemagne","Clovis"]," devient roi."]}
];
// l’ordre des choix affichés est mélangé de façon fixe ; la bonne réponse est toujours le premier mot des listes ci-dessus
const mix=(a,s)=>a.map((v,i)=>[v,(i*7+s*3)%5]).sort((x,y)=>x[1]-y[1]).map(x=>x[0]);

const OR=[["Chute de l’Empire romain",476],["Clovis devient roi des Francs",481],["Baptême de Clovis à Reims",496],["Pépin le Bref devient roi",751],["Charlemagne couronné empereur",800],["Traité de Verdun",843],["Siège de Paris par les Vikings",885],["Hugues Capet devient roi",987]];
const OR0=[4,1,6,0,7,3,5,2];

const WHO=[
 ["Je suis la femme de Clovis, une princesse burgonde. J’ai poussé mon mari à devenir chrétien.","Clotilde"],
 ["Je suis l’évêque de Reims. J’ai baptisé Clovis.","Rémi"],
 ["Je suis un roi mérovingien très brillant. Saint Éloi est mon conseiller.","Dagobert"],
 ["Je suis une reine mérovingienne accusée d’avoir fait tuer dix rois.","Brunehaut"],
 ["J’étais maire du palais. En 751, je suis devenu le premier roi carolingien.","Pépin le Bref"],
 ["J’ai couronné Charlemagne empereur à Rome.","Léon III"],
 ["J’ai écrit la Vie de Charlemagne.","Eginhard"],
 ["J’ai reçu la Francie occidentale en 843.","Charles le Chauve"],
 ["Comte de Paris, j’ai résisté aux Vikings en 885.","Eudes"],
 ["Couronné en 987, je fonde la dynastie des Capétiens.","Hugues Capet"]
];
const WNAMES=[...WHO.map(w=>w[1])].sort((a,b)=>a.localeCompare(b,"fr"));

const VF=[
 ["Le Moyen Âge commence en 476.",1,"Avec la chute de l’Empire romain d’Occident."],
 ["Clovis a été baptisé par le pape.",0,"Par l’évêque Rémi, à Reims."],
 ["En 511, la capitale du royaume de Clovis est Paris.",1,""],
 ["Les Mérovingiens règnent avant les Carolingiens.",1,"Mérovingiens (Ve-VIIIe s.), puis Carolingiens (VIIIe-Xe s.)."],
 ["Charlemagne est le fils de Clovis.",0,"Il est le fils de Pépin le Bref."],
 ["Charlemagne veut reconstruire l’Empire romain.",1,""],
 ["Les missi dominici rendent la justice à la place des comtes.",0,"Ils contrôlent les comtes."],
 ["Au traité de Verdun, l’empire est partagé entre les trois fils de Louis le Pieux.",1,""],
 ["Les Vikings veulent surtout conquérir des terres pour s’y installer.",0,"Ils viennent surtout pour piller."],
 ["Hugues Capet est le dernier roi carolingien.",0,"Il est le premier roi capétien."]
];

const LEX=[
 ["Monarchie","Système où le pouvoir est entre les mains d’une seule personne, le roi."],
 ["Royaume","Territoire gouverné par un roi ; c’est aussi l’ensemble de ses habitants."],
 ["Dynastie","Suite de rois d’une même famille."],
 ["Mérovingiens","Dynastie fondée par Clovis (Ve-VIIIe siècle)."],
 ["Carolingiens","Héritiers de Pépin le Bref, comme Charlemagne (VIIIe-Xe siècle)."],
 ["Capétiens","Dynastie fondée par Hugues Capet en 987."],
 ["Empire","Très grand territoire formé de plusieurs peuples, gouverné par un empereur."],
 ["Évêque","Chef de l’Église chrétienne dans une ville, comme Rémi à Reims."],
 ["Baptême","Cérémonie par laquelle on devient chrétien."],
 ["Alliance","Accord entre des rois ou des peuples pour s’aider."],
 ["Traité","Accord écrit entre plusieurs personnes ou pays, comme à Verdun en 843."],
 ["Attributs impériaux","Objets de l’empereur : manteau pourpre, couronne, sceptre."],
 ["Comte","Chef d’une région (le comté) : justice, lois, impôts."],
 ["Missi dominici","« Envoyés du maître » qui contrôlent les comtes."],
 ["Maire du palais","Chef de la cour qui gouverne à la place des « rois fainéants »."],
 ["Loi salique","Loi des Francs : les filles n’héritent pas de la terre."],
 ["Vikings","Guerriers du nord (Normands) venus sur des drakkars."],
 ["Sarrasins","Nom donné aux musulmans venus du sud."],
 ["Hongrois","Cavaliers venus de l’est."]
];

const $=id=>document.getElementById(id);
const blank=()=>({sel:8,q:{},t:{},tc:{},o:OR0.slice(),oc:false,w:{},wc:false,f:{}});
let S=blank();

function qHtml(k){
 return Q[k].map((q,i)=>{
  const id=k+i,a=S.q[id],done=a!==undefined;
  return `<div class="q"><div class="t">${i+1}. ${q[0]}</div><div class="opts">`+
   q[1].map((o,j)=>`<button data-q="${id}" data-j="${j}" ${done?"disabled":""} class="${done&&j===q[2]?"ok":done&&j===a?"ko":""}">${o}</button>`).join("")+
   `</div>${done?`<div class="fb ${a===q[2]?"ok":"ko"}"><b>${a===q[2]?"Bravo !":"Pas tout à fait."}</b>${q[3]}</div>`:""}</div>`;
 }).join("");
}
function frise(){
 $("track").innerHTML=`<div class="seg m" style="left:${pos(481)}%;width:${pos(751)-pos(481)}%">Mérovingiens</div><div class="seg c" style="left:${pos(751)}%;width:${pos(987)-pos(751)}%">Carolingiens</div>`+
  EV.map((e,i)=>`<button class="dot ${S.sel===i?"on":""}" style="left:${pos(e.y)}%" data-ev="${i}" aria-label="${e.y} : ${e.t}"></button>`).join("");
 $("cards").innerHTML=EV.map((e,i)=>`<button data-ev="${i}" class="${S.sel===i?"on":""}">${e.y}</button>`).join("");
 const e=EV[S.sel];
 $("detail").innerHTML=`<span class="y">${e.y}</span><div><b>${e.t}</b>${e.d}</div>`;
}
function trous(){
 $("trous").innerHTML=TR.map((tx,ti)=>{
  let n=0;
  const body=tx.parts.map(p=>{
   if(typeof p==="string")return p;
   const id=tx.id+"_"+(n++),v=S.t[id]||"",chk=S.tc[tx.id];
   const cls=chk&&v?(v===p[0]?"ok":"ko"):"";
   return `<select id="${id}" data-t="${id}" class="${cls}" aria-label="mot manquant"><option value="">……</option>${mix(p,ti+n).map(o=>`<option ${o===v?"selected":""}>${o}</option>`).join("")}</select>`;
  }).join("");
  const r=trScore(tx);
  return `<h3>${tx.title}</h3><p class="txt">${body}</p><div class="row"><button class="btn" data-act="tcheck" data-g="${tx.id}">Vérifier</button><span class="res">${S.tc[tx.id]?`${r} / ${n} bonnes réponses`:""}</span></div>`;
 }).join("");
}
function trScore(tx){let n=0,ok=0;for(const p of tx.parts)if(typeof p!=="string"){if(S.t[tx.id+"_"+n]===p[0])ok++;n++}return ok}
const trCount=tx=>tx.parts.filter(p=>typeof p!=="string").length;
function order(){
 $("order").innerHTML=S.o.map((k,i)=>{
  const ok=S.oc&&OR[k][1]===[...OR].sort((a,b)=>a[1]-b[1])[i][1];
  return `<li class="${S.oc?(ok?"ok":"ko"):""}"><span class="n">${i+1}</span><span>${OR[k][0]}${S.oc&&ok?` <span class="yr">${OR[k][1]}</span>`:""}</span><button data-up="${i}" aria-label="Monter" ${i===0?"disabled":""}>↑</button><button data-dn="${i}" aria-label="Descendre" ${i===S.o.length-1?"disabled":""}>↓</button></li>`;
 }).join("");
 $("ores").textContent=S.oc?`${oScore()} / ${OR.length} à la bonne place`+(oScore()===OR.length?" : parfait !":""):"";
}
const oScore=()=>S.o.filter((k,i)=>k===i).length;
function who(){
 $("who").innerHTML=WHO.map((w,i)=>{
  const v=S.w[i]||"",c=S.wc&&v?(v===w[1]?"ok":"ko"):"";
  return `<div class="q ${c}"><div>${w[0]}</div><select id="w${i}" data-w="${i}" aria-label="personnage"><option value="">Qui suis-je ?</option>${WNAMES.map(n=>`<option ${n===v?"selected":""}>${n}</option>`).join("")}</select>${S.wc&&c==="ko"?`<div class="fb ko">Réponse : ${w[1]}</div>`:""}</div>`;
 }).join("");
 $("wres").textContent=S.wc?`${wScore()} / ${WHO.length} bonnes réponses`:"";
}
const wScore=()=>WHO.filter((w,i)=>S.w[i]===w[1]).length;
function vf(){
 $("vf").innerHTML=VF.map((v,i)=>{
  const id="vf"+i,a=S.q[id],done=a!==undefined;
  return `<div class="q"><div class="t" style="margin:0">${v[0]}</div><div class="opts">${["Faux","Vrai"].map((o,j)=>`<button data-q="${id}" data-j="${j}" ${done?"disabled":""} class="${done&&j===v[1]?"ok":done&&j===a?"ko":""}">${o}</button>`).join("")}</div>${done?`<div class="fb ${a===v[1]?"ok":"ko"}"><b>${a===v[1]?"Bravo !":"Non."}</b>${v[1]?"C’est vrai.":"C’est faux."} ${v[2]}</div>`:""}</div>`;
 }).join("");
}
function flash(){
 $("flash").innerHTML=LEX.map((l,i)=>`<button data-f="${i}" class="${S.f[i]?"on":""}" aria-pressed="${!!S.f[i]}">${S.f[i]?l[1]:`<span><span class="w">${l[0]}</span><br><span class="h">Touche pour retourner</span></span>`}</button>`).join("");
}
function parts(){
 const qs=k=>[QID(k).filter(id=>S.q[id]===Q[k][+id.slice(k.length)][2]).length,Q[k].length];
 const vfs=[VF.filter((v,i)=>S.q["vf"+i]===v[1]).length,VF.length];
 const tr=TR.reduce((a,tx)=>[a[0]+(S.tc[tx.id]?trScore(tx):0),a[1]+trCount(tx)],[0,0]);
 return [["Clovis",...qs("clovis")],["L’héritage de Clovis",...qs("merov")],["Charlemagne",...qs("charl")],["La fin de l’empire",...qs("fin")],
  ["Frise dans l’ordre",S.oc?oScore():0,OR.length],["Textes à trous",...tr],["Qui suis-je ?",S.wc?wScore():0,WHO.length],["Vrai ou faux",...vfs],["Calculs",...qs("calc")]];
}
function bilan(){
 const P=parts(),tot=P.reduce((a,p)=>a+p[1],0),max=P.reduce((a,p)=>a+p[2],0);
 $("sc").textContent=tot;$("scmax").textContent="/ "+max;$("scbar").style.width=(tot/max*100)+"%";
 $("bil").innerHTML=P.map(p=>`<div class="l"><span>${p[0]}</span><div class="g"><i style="width:${p[1]/p[2]*100}%"></i></div><span class="v">${p[1]} / ${p[2]}</span></div>`).join("");
 const r=tot/max;
 $("msg").textContent=r===1?"Tout est juste : tu es prêt pour l’évaluation !":r>=.75?"Très bien ! Revois les quelques erreurs.":r>=.4?"C’est un bon début, continue à t’entraîner.":"Lis bien les fiches, puis lance-toi dans les défis.";
}
function render(){
 frise();for(const k of["clovis","merov","charl","fin","calc"])$("q-"+k).innerHTML=qHtml(k);
 trous();order();who();vf();flash();bilan();
}

document.addEventListener("click",e=>{
 const b=e.target.closest("button");if(!b)return;const d=b.dataset;
 if(d.ev!==undefined){S.sel=+d.ev;frise();if(b.closest("#track")){const c=document.querySelector(`#cards [data-ev="${d.ev}"]`);if(c&&c.scrollIntoView)c.scrollIntoView({block:"nearest",inline:"center"});}}
 else if(d.q!==undefined){if(S.q[d.q]===undefined){S.q[d.q]=+d.j;render();}}
 else if(d.up!==undefined){const i=+d.up;[S.o[i-1],S.o[i]]=[S.o[i],S.o[i-1]];S.oc=false;order();bilan();}
 else if(d.dn!==undefined){const i=+d.dn;[S.o[i+1],S.o[i]]=[S.o[i],S.o[i+1]];S.oc=false;order();bilan();}
 else if(d.f!==undefined){S.f[d.f]=!S.f[d.f];flash();}
 else if(d.act==="ocheck"){S.oc=true;order();bilan();}
 else if(d.act==="oreset"){S.o=OR0.slice();S.oc=false;order();bilan();}
 else if(d.act==="tcheck"){S.tc[d.g]=true;trous();bilan();}
 else if(d.act==="wcheck"){S.wc=true;who();bilan();}
 else if(d.act==="funflip"){S.f={};flash();}
 else if(d.act==="reset"){S=blank();render();}
});
document.addEventListener("change",e=>{
 const t=e.target;
 if(t.dataset.t){S.t[t.dataset.t]=t.value;const g=t.dataset.t.split("_")[0];if(S.tc[g]){trous();bilan();}}
 else if(t.dataset.w!==undefined){S.w[t.dataset.w]=t.value;if(S.wc){who();bilan();}}
});

const start=d=>{if(d&&d.q)S=Object.assign(blank(),d);render();};
const hot=window.claude&&window.claude.hot;
if(hot&&hot.snapshot)hot.snapshot(()=>S);
if(hot&&hot.ready)hot.ready(start);else start((hot&&hot.data)||{});
})();
