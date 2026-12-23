const a=require('../R1/app.js'),b=require('./bridge.js');
const base={...a.state,draft:{...a.state.draft,format:'MP4 (H.264)',resolution:'1280 × 720',fps:'24',quality:'80',engine:'CPU'}};
const p=b.makeRequest(base,'prism',1),q=b.makeRequest({...base,draft:{...base.draft,fps:'30',quality:'65'}},'orbit',2);
console.log(JSON.stringify({p,q}));

