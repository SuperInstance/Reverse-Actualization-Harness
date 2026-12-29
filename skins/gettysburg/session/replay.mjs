// Play or replay a Gettysburg web-build session, command by command, and write
// the state hash after every command. The web build is deterministic: the same
// commands at the same ticks give the same state, so a played session replays
// exactly from its record (reverse-actualization-harness 0.2).
//
//   node replay.mjs play   <web-ui-dir> <out.json>             an agent plays the scene by a fixed plan
//   node replay.mjs replay <web-ui-dir> <record.json> <out.json>  re-apply a visit record's commands
//
// out.json: { record, steps: [{ i, tick, at, cmd, args, ok, error?, room, state_sha256 }], final_sha256 }
import { pathToFileURL } from 'node:url';
import { readFileSync, writeFileSync } from 'node:fs';
import { join, resolve } from 'node:path';

async function load(ui) {
  const u = p => pathToFileURL(join(resolve(ui), p)).href;
  const { createGame } = await import(u('core/game.js'));
  const { simCashtown } = await import(u('feeds/sim-cashtown.js'));
  const { SCENE_JSONL, START_MAP } = await import(u('scenes/scene-i1.js'));
  return mode => createGame({ feed: simCashtown(), scene: SCENE_JSONL, startMap: START_MAP, mode });
}

function step(game, i, c) {
  const r = game.act({ cmd: c.cmd, ...(c.args || {}) });
  const g = game._debug();
  return { i, tick: g.clock.tick, at: r.ok ? g.decisions[g.decisions.length - 1].at : null, cmd: c.cmd, args: c.args || {}, ok: r.ok,
           ...(r.ok ? {} : { error: r.error }), room: game.view().seat?.room ?? null, state_sha256: g.clock.state_hash() };
}

// A fixed plan an agent seat follows: read the map, wait for news, write to Hill, ride east, wait to the end.
const PLAN = [
  { cmd: 'begin', args: { mode: 'free' } },
  { cmd: 'ask', args: { at: 'cs/lee/map' } },
  { cmd: 'wait' }, { cmd: 'ask', args: { at: 'cs/lee/tray' } }, { cmd: 'wait' },
  { cmd: 'order', args: { kind: 'write', intent: 'report_strength', condition: 'unless_in_force', by: '12:00' } },
  { cmd: 'order', args: { kind: 'ride' } },
  ...Array.from({ length: 12 }, () => ({ cmd: 'wait' })),
  { cmd: 'pause' }, { cmd: 'referee', args: { open: true } }, { cmd: 'referee', args: { open: false } },
];

const [mode, ui, a3, a4] = process.argv.slice(2);
const make = await load(ui);
if (mode === 'play') {
  const game = make('free');
  const steps = [];
  for (const [i, c] of PLAN.entries()) {
    if (game.view().phase === 'end' && c.cmd !== 'referee' && c.cmd !== 'pause') continue;
    steps.push(step(game, i, c));
  }
  const record = game.record();
  writeFileSync(a3, JSON.stringify({ record, steps, final_sha256: record.state_hash }, null, 1) + '\n');
  console.log(`played ${steps.length} commands; ${steps.filter(s => !s.ok).length} refused; final ${record.state_hash.slice(0, 16)}`);
} else if (mode === 'replay') {
  const rec = JSON.parse(readFileSync(a3, 'utf8'));
  const record = rec.record ?? rec;
  const game = make(record.mode || 'free');
  const steps = [];
  for (const [i, c] of record.commands.entries()) {
    const g = game._debug();
    // A command's recorded tick is the tick after it ran. Most commands do not move
    // the clock, so run to that tick first. An order writes and hands over in one
    // tick, so run to the tick before it. A wait moves the clock to the next
    // arrival; where it started is not recorded, and it changes no world state.
    const before = c.cmd === 'order' ? c.tick - 1 : c.cmd === 'wait' ? null : c.tick;
    if (before != null && g.clock.tick < before) g.clock.run_to(before);
    steps.push(step(game, i, c));
  }
  const g = game._debug();
  if (record.tick > g.clock.tick && game.view().phase === 'seat') g.clock.run_to(record.tick);
  const final = g.clock.state_hash();
  writeFileSync(a4, JSON.stringify({ record: game.record(), steps, final_sha256: final }, null, 1) + '\n');
  console.log(`replayed ${steps.length} commands; final ${final.slice(0, 16)}; recorded ${String(record.state_hash).slice(0, 16)}; ${final === record.state_hash ? 'SAME' : 'DIFFERENT'}`);
  process.exitCode = final === record.state_hash ? 0 : 1;
} else {
  console.log('usage: node replay.mjs play <web-ui> <out.json> | replay <web-ui> <record.json> <out.json>');
  process.exitCode = 2;
}
