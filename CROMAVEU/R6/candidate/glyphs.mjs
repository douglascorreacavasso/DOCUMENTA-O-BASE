import {referenceIcons} from './reference-icons.mjs';
import {approvedArt} from './asset-bits.mjs';
export const glyphs={
folder:'<path d="M3 6a2 2 0 0 1 2-2h5l2 3h7a2 2 0 0 1 2 2v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1z"/>',
network:'<circle cx="6" cy="18" r="2.6"/><circle cx="12" cy="5" r="2.6"/><circle cx="20" cy="13" r="2.6"/><path d="M7 15.5l4-8m3 0 4 4m-9 5 8-2"/>',
grid:'<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M3 15h18M9 3v18m6-18v18"/>',
layers:'<path d="m12 3 10 6-10 6L2 9zM2 13l10 6 10-6M2 17l10 5 10-5"/>',
cube:'<path d="m12 2 10 6v9l-10 6-10-6V8zM2 8l10 6 10-6M12 14v9M7 5l10 6"/>',
overlap:'<rect x="4" y="3" width="13" height="15" rx="2"/><rect x="8" y="7" width="13" height="14" rx="2"/>',
play:'<path d="m6 3 15 9-15 9z"/>',
checkCircle:'<circle cx="12" cy="12" r="10"/><path d="m7 12 3 3 6-7"/>',
book:'<path d="M12 5v16M3 4c4-1 7 0 9 2 2-2 5-3 9-2v16c-4-1-7 0-9 2-2-2-5-3-9-2z"/>',
upload:'<path d="M12 16V3m-5 5 5-5 5 5M4 14v6h16v-6"/>',
pointer:'<path d="M5 3v17l5-5 4 7 3-2-4-7h7z"/>',
rect:'<rect x="4" y="4" width="16" height="16" rx="1"/>',
text:'<path d="M5 4h14M12 4v16m-5 0h10"/>',
ellipse:'<circle cx="12" cy="12" r="8.5"/>',
pen:'<path d="m4 16-1 5 5-1L21 7l-4-4zM14 6l4 4"/>',
crop:'<path d="M8 3H3v5m13-5h5v5M3 16v5h5m13-5v5h-5"/>',
tiles:'<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
hand:'<path d="M8 12V5a1.5 1.5 0 0 1 3 0v5-7a1.5 1.5 0 0 1 3 0v7-5a1.5 1.5 0 0 1 3 0v7-4a1.5 1.5 0 0 1 3 0v7c0 5-4 8-8 8-3 0-5-2-7-5l-3-4c-1-2 1-4 3-2z"/>',
search:'<circle cx="10" cy="10" r="6"/><path d="m15 15 6 6"/>',
bell:'<path d="M18 8a6 6 0 0 0-12 0c0 5-2 6-3 8h18c-1-2-3-3-3-8M10 20h4"/>',
chevron:'<path d="m6 9 6 6 6-6"/>',
eye:'<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
desktop:'<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M12 17v4m-5 0h10"/>',
tablet:'<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M11 19h2"/>',
mobile:'<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 19h2"/>',
plus:'<path d="M12 5v14M5 12h14"/>',
more:'<circle cx="5" cy="12" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/>',
home:'<path d="m3 11 9-8 9 8v10h-6v-7H9v7H3z"/>',
calendar:'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M8 3v5m8-5v5M3 10h18"/>',
clock:'<circle cx="12" cy="12" r="9"/><path d="M12 6v6l4 3"/>',
barChart:'<path d="M4 21v-8h4v8m4 0V8h4v13m4 0V3h3v18"/>',
target:'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
settings:'<circle cx="12" cy="12" r="4"/><path d="m12 2 3 3 4-1 1 4 2 3-2 3-1 4-4-1-3 3-3-3-4 1-1-4-2-3 2-3 1-4 4 1z"/>',
menu:'<path d="M3 6h18M3 12h18M3 18h18"/>',
check:'<path d="m5 12 4 4 10-10"/>',
zap:'<path d="m13 2-9 12h7l-1 8 10-13h-8z"/>',
alignStart:'<path d="M4 3v18m3-15h14M7 12h9m-9 6h14"/>',
alignCenter:'<path d="M12 3v18M4 6h16M7 12h10M4 18h16"/>',
alignEnd:'<path d="M20 3v18M3 6h14m-9 6h9M3 18h14"/>',
horizontal:'<path d="M4 12h16m-4-4 4 4-4 4M8 8l-4 4 4 4"/>',
vertical:'<path d="M12 4v16m-4-4 4 4 4-4M8 8l4-4 4 4"/>',
expand:'<path d="M14 4h6v6m-6 0 6-6M10 20H4v-6m6 0-6 6"/>',
info:'<circle cx="12" cy="12" r="10"/><path d="M12 11v6M12 7h.01"/>',
guides:'<path d="M4 3v18M12 3v18M20 3v18"/>',
};
export function icon(name,size=20,stroke='currentColor'){if(Object.hasOwn(referenceIcons,name)&&stroke==='currentColor')return '<img class="ref-icon" src="assets/'+referenceIcons[name]+'" width="'+size+'" height="'+size+'" alt="" aria-hidden="true">';return '<svg xmlns="http://www.w3.org/2000/svg" width="'+size+'" height="'+size+'" viewBox="0 0 24 24" fill="none" stroke="'+stroke+'" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+(glyphs[name]||glyphs.rect)+'</svg>'}
export const assetNames=[...Object.keys(glyphs),'books','avatar','wave','ring','notification','checkBox','emptyBox','homeFilled'];
export function assetMarkup(name,prefix,color){
 if(Object.hasOwn(approvedArt,name))return '<image width="100" height="100" preserveAspectRatio="none" href="data:image/png;base64,'+approvedArt[name]+'"/>';
 if(name==='books')return '<defs><linearGradient id="'+prefix+'book" x1="0" y1="0" x2="0.8" y2="1"><stop stop-color="#ffd7b7"/><stop offset="1" stop-color="#ce936d"/></linearGradient><linearGradient id="'+prefix+'pages"><stop stop-color="#fff9ee"/><stop offset="1" stop-color="#ded0c1"/></linearGradient><filter id="'+prefix+'shadow"><feDropShadow dx="2" dy="5" stdDeviation="3" flood-color="#9d6e4e" flood-opacity=".25"/></filter></defs><g filter="url(#'+prefix+'shadow)"><path d="M8 64 64 46 96 57 96 72 42 90 8 78z" fill="#b58363"/><path d="M9 64 63 47 94 58 42 76z" fill="#e7c09f"/><path d="M10 67 42 79 93 61 93 71 42 88 10 76z" fill="url(#'+prefix+'pages)"/><path d="M14 45 68 28 96 41 96 56 43 72 14 59z" fill="#c58c64"/><path d="M15 45 68 28 95 41 43 59z" fill="#f3c6a6"/><path d="M15 48 43 61 94 45 94 55 43 70 15 58z" fill="url(#'+prefix+'pages)"/><path d="M17 26 62 13 94 24 94 39 48 54 17 40z" fill="#c7895f"/><path d="M17 26 62 13 94 24 48 40z" fill="url(#'+prefix+'book)"/><path d="M18 29 48 42 93 27 93 37 48 52 18 39z" fill="url(#'+prefix+'pages)"/><path d="M21 34 46 45M21 37 46 49M18 54 40 65M13 73 40 83" stroke="#ad9079" opacity=".55" stroke-width="1"/></g>';
 if(name==='avatar')return '<defs><radialGradient id="'+prefix+'av"><stop stop-color="#ecd0b4"/><stop offset="1" stop-color="#b98b71"/></radialGradient><clipPath id="'+prefix+'clip"><circle cx="50" cy="50" r="48"/></clipPath></defs><g clip-path="url(#'+prefix+'clip)"><rect width="100" height="100" fill="#cbb6a9"/><ellipse cx="50" cy="59" rx="31" ry="44" fill="#352721"/><ellipse cx="50" cy="109" rx="42" ry="30" fill="#796458"/><path d="M43 65v19l7 8 10-9-2-18" fill="#bf8e73"/><ellipse cx="51" cy="45" rx="22" ry="30" fill="url(#'+prefix+'av)"/><path d="M26 37C27 8 69 5 77 38L64 24 42 20z" fill="#392922"/><path d="M30 32q-10 24 1 49l-9 3q-16-47 4-64m45 11q11 26 1 48l9 4q15-43-8-63" fill="#48332b"/><ellipse cx="43" cy="43" rx="2.7" ry="2" fill="#2c2424"/><ellipse cx="59" cy="43" rx="2.7" ry="2" fill="#2c2424"/><path d="M47 54q4 3 8 0m-11 8q7 5 14 0" stroke="#9d5d58" stroke-width="2" fill="none"/></g><circle cx="50" cy="50" r="48" fill="none" stroke="#fff" stroke-width="2"/>';
 if(name==='homeFilled')return '<path d="M8 46 50 10 92 46V90H66V59H34V90H8z" fill="'+color+'"/>';
 if(name==='ring')return '<defs><linearGradient id="'+prefix+'ring" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#f9b59c"/><stop offset="1" stop-color="#cf7664"/></linearGradient></defs><circle cx="50" cy="50" r="39" fill="none" stroke="#e5ccc0" stroke-width="10"/><circle cx="50" cy="50" r="39" fill="none" stroke="url(#'+prefix+'ring)" stroke-width="10" stroke-linecap="round" stroke-dasharray="186 245" transform="rotate(-90 50 50)"/>';
 if(name==='checkBox'||name==='emptyBox')return '<rect x="6" y="6" width="88" height="88" rx="19" fill="'+(name==='checkBox'?'#403944':'none')+'" stroke="#9e9298" stroke-width="5"/>'+(name==='checkBox'?'<path d="m25 50 15 16 34-37" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>':'');
 if(name==='notification')return '<g transform="scale(4.1667)" fill="none" stroke="'+color+'" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round">'+glyphs.bell+'</g><circle cx="75" cy="28" r="13" fill="#ed8c79"/>';
 return '<g transform="scale(4.1667)" fill="none" stroke="'+color+'" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round">'+(glyphs[name]||glyphs.rect)+'</g>';
}
