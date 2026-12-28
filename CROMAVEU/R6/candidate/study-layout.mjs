import * as c from './core.mjs';
const A=[];
const add=(role,type,d,t,m,style={})=>A.push({role,type,d,t,m,style});
const R=(role,d,t,m,fill,radius=8,stroke)=>add(role,'rect',d,t,m,{fill,radius,...(stroke?{stroke,strokeWidth:1.1}:{})});
const T=(role,d,t,m,text,size=18,weight=400,fill='#1f1a2e')=>add(role,'text',d,t,m,{text,fontSize:size,fontWeight:weight,fill,radius:0});
const I=(role,d,t,m,asset,fill='#1f1a2e')=>add(role,'rect',d,t,m,{asset,fill,radius:0});
R('base',[0,0,720,640],[0,0,390,640],[0,0,205,640],'#f8f1ed',0);
R('sidebar',[0,0,170,640],null,null,'#2c2533',0);
I('logo',[24,33,20,22],[65,22,17,19],null,'book','#f9f6f5');
T('brand',[55,30,109,29],[90,18,140,26],[47,17,107,24],'Meu Estudo',16,600,'#fffdfb');
R('navActive',[9,86,152,36],null,null,'#4a434e',8);
const labels=[['home','home','Início'],['plan','calendar','Planejamento'],['mat','book','Matérias'],['review','clock','Revisões'],['performance','barChart','Desempenho'],['goal','target','Metas']];
labels.forEach(([role,asset,label],i)=>{
 const y=89+i*43, mobX=[15,68,119,null,null,null][i];
 I(role+'Icon',[23,y+7,17,17],null,mobX!==null?[mobX,586,16,16]:null,asset,'#fffdfb');
 T(role+'Label',[53,y+2,108,30],null,mobX!==null?[mobX-5,606,46,20]:null,label,15,400,'#f7f1ef');
});
I('settingsIcon',[23,595,18,18],null,[170,587,16,16],'settings','#fffdfb');
T('settingsLabel',[53,591,108,28],null,[160,606,42,20],'Configurações',14,400,'#f7f1ef');
I('hamburger',null,[14,22,18,18],[14,20,16,16],'menu','#312a35');
T('title',[196,36,322,39],[18,62,235,38],[13,58,178,26],'Olá, Lara!',25,700);
I('wave',[300,46,30,30],[120,72,29,29],[92,58,21,21],'wave');
T('subtitle',[196,84,420,29],[18,101,310,30],[13,84,181,24],'Hora de evoluir nos estudos.',17,400,'#514854');
I('search',[550,39,28,28],[257,21,20,20],null,'search','#4d4650');
I('notice',[606,38,27,28],[310,21,20,20],[167,20,18,18],'notification','#534955');
I('avatar',[659,37,37,37],[345,17,32,32],null,'avatar');
R('weekCard',[193,136,507,145],[17,140,356,116],[12,122,181,101],'#faf0e8',12,'#e8dbd5');
T('weekTitle',[215,158,300,34],[34,153,242,28],[23,131,113,21],'Plano da semana',23,700);
T('weekSubtitle',[215,194,285,24],[34,182,235,24],[23,154,115,19],'4 de 6 blocos concluídos',16,400,'#554b54');
R('weekTrack',[215,237,278,16],[34,215,205,14],[23,190,74,11],'#eedfd8',8);
R('weekProgress',[215,237,205,16],[34,215,158,14],[23,190,45,11],'#f3a28c',8);
T('weekPercent',[496,228,72,29],[248,205,70,23],[105,180,39,21],'67%',17,700);
I('books',[555,160,152,113],[281,157,94,77],[131,149,66,58],'books');
R('todayCard',[193,304,265,269],[17,279,356,192],[12,239,181,165],'#f9f2ee',13,'#e5d8d2');
T('todayTitle',[204,314,230,32],[30,286,250,26],[24,246,155,24],'Hoje',21,700);
T('todayDate',[204,345,220,24],[30,314,200,21],[24,270,150,18],'Ter, 14 de jan',14,400,'#63565b');
const today=[['law','Direito Constitucional','1h 30min'],['port','Português – Revisão','1h'],['logic','Raciocínio Lógico','1h']];
today.forEach(([key,name,duration],i)=>{
 const dy=377+i*67,ty=343+i*43,my=294+i*35;
 R(key+'row',[195,dy,259,64],[18,ty,354,42],[13,my,179,34],'#f9f2ee',9,'#eee0d9');
 I(key+'check',[207,dy+11,29,29],[30,ty+6,24,24],[21,my+8,18,18],i===0?'checkBox':'emptyBox');
 T(key+'label',[254,dy+5,195,28],[65,ty+2,235,28],[49,my+3,139,20],name,16,700);
 T(key+'time',[254,dy+32,182,27],[270,ty+4,84,24],null,duration,14,400,'#534a51');
});
R('monthCard',[469,316,231,258],[17,489,356,137],[12,424,181,137],'#f9eee7',16,'#e8dad2');
T('monthTitle',[490,330,191,31],[34,500,280,25],[23,435,155,22],'Progresso do mês',16,700);
I('chart',[655,337,24,24],[338,505,18,19],[168,444,17,18],'barChart','#6e646a');
I('ring',[479,402,111,111],[24,531,98,98],[17,472,80,80],'ring');
T('ringValue',[507,436,70,37],[54,555,52,29],[34,498,46,25],'76%',23,700);
T('hours',[599,425,94,32],[149,546,192,29],[104,485,89,21],'15 h 20 min',17,700);
T('hoursDetail',[599,460,95,25],[149,576,200,25],[104,509,89,20],'de 20 h',14,400,'#5c5157');
T('hoursNext',[599,480,95,25],null,null,'planejadas',14,400,'#5c5157');
R('bottomNav',null,null,[0,574,205,66],'#f8f2ef',7,'#e5d6d1');
// Move navigation icons above the mobile tabbar without duplicating content. Base deck keeps these roles editable.
export const studyRoles=A;
export const isStudy=p=>p.screen.name==='Estudo responsivo'&&p.screen.height===640;
export function studyProject(){
 let s=c.createProject('Exemplo fictício','Estúdio de Estudos');
 return c.change(s,n=>{
 n.tokens={surface:'#FFFFFF',primary:'#826BFF',accent:'#F05EA8',warm:'#FFB18E',success:'#55E1CF',ink:'#F7F4FF',textPrimary:'#1F1A2E',textSecondary:'#5B5471'};
 n.screen.height=640;n.screen.name='Estudo responsivo';
 n.screen.items=A.map(o=>{
 const d=o.d||[0,0,10,10];let [x,y,w,h]=d;
 return c.shape(o.type,x,y,{w,h,token:o.type==='text'?'textPrimary':'surface',role:o.role,hiddenDesktop:!o.d,...o.style});
 });
 });
}
export function studyProjection(p,width,height){
 if(!isStudy(p))return null;let key=width>250?'t':'m',out=[],sx=width/(key==='t'?390:205),sy=height/640;
 for(let a of p.screen.items){let o=A.find(x=>x.role===a.role);if(!o){out.push({...a,x:a.x*width/720,w:a.w*width/720,hiddenDesktop:false});continue}
 let r=o[key];if(!r||(['ring','ringValue'].includes(a.role)&&a.hiddenDesktop))continue;let delta=o.d?[a.x-o.d[0],a.y-o.d[1],a.w-o.d[2],a.h-o.d[3]]:[0,0,0,0];let [x,y,w,h]=r.map((v,i)=>v+(i%2===0?delta[i]*width/720:delta[i]*.7));if(w<1||h<1)continue;
 let st={...a,x:x*sx,y:y*sy,w:w*sx,h:h*sy,hiddenDesktop:false,fontSize:Math.max(10,(a.fontSize||18)*(key==='t'?.95:.79))};
 if(key==='m'&&['homeIcon','planIcon','matIcon','settingsIcon'].includes(a.role))st.fill='#443640';
 if(key==='m'&&['homeLabel','planLabel','matLabel','settingsLabel'].includes(a.role)){st.fill='#524651';st.fontSize=11;st.text={homeLabel:'Início',planLabel:'Plano',matLabel:'Matérias',settingsLabel:'Mais'}[a.role]}
 if(a.role==='brand'){st.fill='#1f1a2e';st.fontSize=key==='m'?14:14;st.fontWeight=700}
 if(a.role==='logo')st.fill='#1f1a2e';
 if(a.role==='weekSubtitle'&&key==='m'){st.text='4 de 6 blocos';st.fontSize=10;out.push({...st,text:'concluídos',y:st.y+13,fontSize:9})}if(a.role==='weekTitle')st.fontSize=key==='m'?13.5:20;if(key==='m'&&['lawlabel','portlabel','logiclabel'].includes(a.role))st.fontSize=11;
 if(a.role==='hoursDetail'&&key==='t'){const next=p.screen.items.find(q=>q.role==='hoursNext');if(next)st.text=a.text+' '+next.text}
 if(a.role==='settingsIcon'&&key==='m')st.asset='more';if(a.role==='homeIcon'&&key==='m')st.asset='homeFilled';if(a.role==='monthTitle'&&key==='m')st.fontSize=13.3;if(a.role==='ringValue'&&key==='t')st.fontSize=20;
 if(a.role==='ringValue'&&key==='m')st.fontSize=17;
 out.push(st)
 }
 if(key==='m'){let tab=out.findIndex(x=>x.role==='bottomNav');if(tab>=0){let a=out.splice(tab,1)[0];out.splice(1,0,a)}}
 return out;
}
