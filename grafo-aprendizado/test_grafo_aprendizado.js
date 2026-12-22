'use strict';
const assert = require('node:assert/strict');
const Grafo = require('./grafo_aprendizado.js');
function memoria() { const m = new Map(); return { getItem: k => m.has(k) ? m.get(k) : null, setItem: (k, v) => m.set(k, String(v)), m }; }
let ok = 0; function t(nome, f) { f(); ok++; console.log('ok -', nome); }
t('registra e soma', () => { const g = new Grafo('T', { armazenamento: null });
  g.registrar('i', 'abrir', 'ed', true); g.registrar('i', 'abrir', 'ed', true); g.registrar('i', 'abrir', 'er', false);
  const a = g.arestas('i'); assert.equal(a.find(x => x.destino === 'ed').acertos, 2); assert.equal(a.find(x => x.destino === 'er').erros, 1);
  assert.deepEqual(g.estatisticas(), { estados: 3, acoes: 1, arestas: 2, eventos: 3 }); });
t('sugere por confiança', () => { const g = new Grafo('T', { armazenamento: null });
  for (let i = 0; i < 20; i++) g.registrar('s', 'confiavel', 't', true); g.registrar('s', 'sorte', 't', true);
  for (let i = 0; i < 5; i++) g.registrar('s', 'ruim', 't', false);
  assert.deepEqual(g.sugerir('s').map(x => x.acao), ['confiavel', 'sorte', 'ruim']); assert.equal(g.sugerir('s', 3, 0.5).length, 1); assert.deepEqual(g.sugerir('nada'), []); });
t('laplace', () => { const g = new Grafo('T', { armazenamento: null }); assert.equal(g.probabilidade('x', 'y'), 0.5); g.registrar('x', 'y', 'z', true); assert.equal(g.probabilidade('x', 'y'), 2 / 3); });
t('persistência', () => { const m = memoria(); const g = new Grafo('P', { armazenamento: m }); g.registrar('a', 'b', 'c', true);
  const g2 = new Grafo('P', { armazenamento: m }); assert.equal(g2.estatisticas().eventos, 1); });
t('dado corrompido não quebra', () => { const m = memoria(); m.setItem('grafo-aprendizado:P', '{lixo'); const g = new Grafo('P', { armazenamento: m }); assert.equal(g.estatisticas().eventos, 0); });
t('idempotente', () => { const g = new Grafo('T', { armazenamento: null }); g.registrar('a', 'b', 'c', true, 1, null, 'e1'); g.registrar('a', 'b', 'c', true, 1, null, 'e1'); assert.equal(g.arestas()[0].acertos, 1); });
t('validação', () => { const g = new Grafo('T', { armazenamento: null }); assert.throws(() => g.registrar('', 'b', 'c', true)); assert.throws(() => g.registrar('a', 'b', 'c', true, 0)); assert.throws(() => new Grafo('')); });
t('formato MNEMOS', () => { const g = new Grafo('T', { armazenamento: null }); g.registrar('a', 'b', 'c', false, 1, { tela: 1 });
  const e = g.exportarMnemos()[0]; ['project', 'task', 'schema_id', 'x', 'y', 'event_id', 'source'].forEach(k => assert.ok(k in e)); assert.equal(e.y, false); assert.equal(e.schema_id, 'grafo-transicao-v1'); });
t('ida e volta JSON', () => { const g = new Grafo('T', { armazenamento: null }); g.registrar('a', 'b', 'c', true); g.registrar('a', 'b', 'd', false);
  const d = JSON.parse(JSON.stringify(g.exportarJson())); const g2 = new Grafo('O', { armazenamento: null });
  assert.equal(g2.importarJson(d), 2); assert.equal(g2.importarJson(d), 0); assert.deepEqual(g2.arestas(), g.arestas()); });
t('teto de eventos mantém os pesos', () => { const g = new Grafo('T', { armazenamento: null, maxEventos: 3 });
  for (let i = 0; i < 5; i++) g.registrar('a', 'b', 'c', true, 1, null, 'e' + i);
  assert.deepEqual(g.exportarMnemos().map(e => e.event_id), ['e2', 'e3', 'e4']); assert.equal(g.arestas()[0].acertos, 5); });
console.log(ok + ' testes passaram');
