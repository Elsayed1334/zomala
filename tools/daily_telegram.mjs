// Daily Telegram question bot for @ItqanDailyBot -> @ItqanSOCPA (SOCPA) + @MahasabaBasata (IFRS) channels + DM subscribers.
// Modes: node tools/daily_telegram.mjs          -> poll subs + send today's questions (each channel its own + DMs)
//        node tools/daily_telegram.mjs --poll   -> poll subs only (welcome /stop handling)
//        node tools/daily_telegram.mjs --ifrs-only -> post only today's IFRS question to the IFRS channel (no DMs)
//        node tools/daily_telegram.mjs --delete <chat> <msg_id> -> delete a channel message (cleanup)
// Deterministic pick MUST stay identical to daily.js on the site.
import { readFileSync, writeFileSync, existsSync } from 'fs';

const TOKEN = process.env.TELEGRAM_BOT_TOKEN;
if (!TOKEN) { console.error('TELEGRAM_BOT_TOKEN missing'); process.exit(1); }
const CHANNEL = '@ItqanSOCPA';
const CHANNEL_IFRS = '@MahasabaBasata'; // «اتقان IFRS» channel
const IFRS_FILES = ['data_core.js','data_b.js','data_c.js','data_d.js','data_e.js','data_f.js','data_g.js','data_grp.js','data_h.js','data_i.js'];
const STATE = 'data/tg_state.json';
const API = 'https://api.telegram.org/bot' + TOKEN + '/';
const POLL_ONLY = process.argv.includes('--poll');
const POLL_SUBS_ONLY = process.argv.includes('--poll-subs-only');
const IFRS_ONLY = process.argv.includes('--ifrs-only');
const DEL_IDX = process.argv.indexOf('--delete');

function riyadhMinutes() {
  const n = new Date();
  const r = new Date(n.getTime() + (n.getTimezoneOffset() + 180) * 60000);
  return r.getHours() * 60 + r.getMinutes();
}
function riyadhDate() {
  const n = new Date();
  const r = new Date(n.getTime() + (n.getTimezoneOffset() + 180) * 60000);
  return r.getFullYear() + '-' + (r.getMonth() + 1) + '-' + r.getDate();
}
function pickIndex(d, len) { // identical to zomala daily.js
  let h = 7;
  for (let i = 0; i < d.length; i++) h = (h * 31 + d.charCodeAt(i)) | 0;
  return (h >>> 0) % len;
}
function loadZomala() {
  const js = readFileSync('zomala-data.js', 'utf8');
  const w = {};
  new Function('window', js)(w); // defines window.ZDATA
  return w.ZDATA;
}
async function loadIfrs() {
  const w = {};
  for (const f of IFRS_FILES) {
    const r = await fetch('https://itqan-ifrs.com/' + f);
    if (!r.ok) throw new Error('fetch ' + f + ' -> ' + r.status);
    new Function('window', await r.text())(w); // defines window.STD
  }
  const out = [];
  for (const s of (w.STD || [])) for (const q of (s.q || [])) out.push({ sid: s.id, sta: s.ta, q });
  return out;
}
function fmtIfrs(tag, item, link) {
  const letters = ['🇦', '🇧', '🇨', '🇩'];
  const q = item.q;
  const opts = q.o.map((op, i) => letters[i] + ' ' + esc(op[0])).join('\n');
  const ans = letters[q.c] + ' ' + esc(q.o[q.c][0]) + '\n' + esc((q.x && q.x[0]) || '');
  return '<b>' + esc(tag) + '</b>\n<i>' + esc(item.sid + ' — ' + item.sta) + '</i>\n\n' + esc(q.a) + '\n\n' + opts +
    '\n\n<tg-spoiler>✅ ' + ans + '</tg-spoiler>' +
    '\n\n<i>تدرّب أكثر 👇</i>\n' + link;
}
async function tg(method, body) {
  const r = await fetch(API + method, {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body || {})
  });
  return r.json();
}
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

function fmt(tag, q, link) {
  const letters = ['🇦', '🇧', '🇨', '🇩'];
  const opts = q.o.map((op, i) => letters[i] + ' ' + esc(op[0])).join('\n');
  const ans = letters[q.c] + ' ' + esc(q.o[q.c][0]) + '\n' + esc((q.x && q.x[0]) || '');
  return '<b>' + esc(tag) + '</b>\n\n' + esc(q.ar) + '\n\n' + opts +
    '\n\n<tg-spoiler>✅ ' + ans + '</tg-spoiler>' +
    '\n\n<i>تدرّب أكثر 👇</i>\n' + link;
}

async function main() {
  // Scheduled (cron) sender runs must not post before 08:00 Riyadh. GitHub often delays the
  // 05:00 UTC cron by many hours, and such a late run would otherwise post the NEXT day's
  // question at ~1 AM (seen 2026-12-12 and 2026-12-15). The 15-min poll path is the reliable
  // 08:00 sender; a manual workflow_dispatch always posts immediately.
  const RMIN0 = (process.env.RIYADH_MIN_OVERRIDE ? +process.env.RIYADH_MIN_OVERRIDE : riyadhMinutes());
  const EVENT = (process.env.EVENT_NAME || '').trim();
  if (!POLL_ONLY && !POLL_SUBS_ONLY && EVENT === 'schedule' && RMIN0 < 8 * 60) {
    console.log('scheduled sender: riyadh minutes', RMIN0, '< 480 - skipping, the poll path posts at 08:00');
    return;
  }
  let st = { offset: 0, subs: [] };
  if (existsSync(STATE)) st = JSON.parse(readFileSync(STATE, 'utf8'));

  // 1) poll updates: /start subscribe, /stop unsubscribe
  const up = await tg('getUpdates', { offset: st.offset + 1, timeout: 0, limit: 100 });
  if (!up.ok) console.error('getUpdates failed:', JSON.stringify(up)); 
  let changed = false;
  for (const u of (up.result || [])) {
    st.offset = Math.max(st.offset, u.update_id); changed = true;
    const m = u.message; if (!m || !m.text) continue;
    const id = m.chat.id;
    if (m.text.startsWith('/start')) {
      if (!st.subs.includes(id)) st.subs.push(id);
      st.welcomed = st.welcomed || [];
      if (!st.welcomed.includes(id)) { // welcome once ever, even if state rolls back
        st.welcomed.push(id);
        await tg('sendMessage', { chat_id: id, text: 'أهلًا بيك 👋 هيوصلك كل صباح (٨:٠٠ بتوقيت السعودية) سؤال زمالة SOCPA + سؤال IFRS بالإجابة والتفسير.\n/stop لإلغاء الاشتراك في أي وقت.' });
      }
      console.log('new subscriber', id);
    } else if (m.text.startsWith('/stop') && st.subs.includes(id)) {
      st.subs = st.subs.filter(x => x !== id);
      await tg('sendMessage', { chat_id: id, text: 'تم إلغاء اشتراكك. بالتوفيق 🤍' });
      console.log('unsubscribed', id);
    }
  }
  writeFileSync(STATE, JSON.stringify(st, null, 1) + '\n');
  console.log('subs:', st.subs.length, 'offset:', st.offset, 'changed:', changed);

  if (DEL_IDX >= 0) { // cleanup: delete one channel message and stop
    const dchat = process.argv[DEL_IDX + 1], dmid = +process.argv[DEL_IDX + 2];
    const dr = await tg('deleteMessage', { chat_id: dchat, message_id: dmid });
    console.log('delete result:', JSON.stringify(dr).slice(0, 300));
    return;
  }
  if (POLL_SUBS_ONLY) {
    console.log('subscriber poll only; skipping daily questions and DMs');
    return;
  }

  // poll runs are the reliable sender: they post once the Riyadh clock is >= 08:00,
  // and dedupe (lastSocpaDate/lastIfrsDate/lastDmDate) prevents any repeat.
  const RMIN = (process.env.RIYADH_MIN_OVERRIDE ? +process.env.RIYADH_MIN_OVERRIDE : riyadhMinutes());
  if (POLL_ONLY && RMIN < 8 * 60) {
    console.log('poll: riyadh minutes', RMIN, '< 480 - not posting yet');
    return;
  }
  if (POLL_ONLY) console.log('poll: riyadh minutes', RMIN, '>= 480 - posting if not already sent');
  if (process.argv.includes('--announce-ifrs')) { // one-off approved post to @MahasabaBasata
    const txt = readFileSync('data/announce_ifrs.txt', 'utf8').trim();
    const ar = await tg('sendMessage', { chat_id: CHANNEL_IFRS, text: txt });
    console.log('announce result:', ar.ok ? 'OK message_id=' + ar.result.message_id : JSON.stringify(ar).slice(0, 300));
    return;
  }

  // 1b) edit mode: rebuild today's message and edit an existing channel post
  const EDIT_ID = (process.env.EDIT_MSG_ID || '').trim();
  if (EDIT_ID) {
    const d0 = riyadhDate();
    const z0 = loadZomala();
    const q0 = z0.qs[pickIndex(d0, z0.qs.length)];
    const m0 = fmt('📅 سؤال اليوم — زمالة SOCPA (' + d0 + ')', q0, 'https://elsayed1334.github.io/zomala/daily.html');
    const ed = await tg('editMessageText', { chat_id: CHANNEL, message_id: +EDIT_ID, text: m0, parse_mode: 'HTML', disable_web_page_preview: true });
    console.log('edit result:', JSON.stringify(ed).slice(0, 300));
    return;
  }

  // 2) today's questions: SOCPA -> @ItqanSOCPA, IFRS -> @MahasabaBasata (each channel its own)
  const d = riyadhDate();
  const z = loadZomala();
  const zq = z.qs[pickIndex(d, z.qs.length)];
  const msg = fmt('📅 سؤال اليوم — زمالة SOCPA (' + d + ')', zq, 'https://elsayed1334.github.io/zomala/daily.html');

  let channelPostFailed = false;
  let imsg = null;
  try {
    const ib = await loadIfrs();
    const iq = ib[pickIndex(d, ib.length)];
    imsg = fmtIfrs('📅 سؤال اليوم — IFRS (' + d + ')', iq, 'https://itqan-ifrs.com/');
    console.log('ifrs pick:', iq.sid, 'bank size:', ib.length);
  } catch (e) { console.error('IFRS bank load failed:', e.message); channelPostFailed = true; }

  // 3) channel posts (bot must be admin in each channel) — idempotent per Riyadh date
  if (!IFRS_ONLY) {
    if (st.lastSocpaDate === d || (st.lastSocpaTextDate === d && st.lastSocpaText === msg)) { console.log('SOCPA already posted for', d, '- skipping channel + DMs'); }
    else {
      const ch = await tg('sendMessage', { chat_id: CHANNEL, text: msg, parse_mode: 'HTML', disable_web_page_preview: true });
      if (!ch.ok) { console.error('CHANNEL POST FAILED (bot admin in @ItqanSOCPA?):', JSON.stringify(ch)); channelPostFailed = true; }
      else { console.log('channel message id:', ch.result.message_id); st.lastChannelMsgId = ch.result.message_id; st.lastSocpaDate = d; st.lastSocpaTextDate = d; st.lastSocpaText = msg; writeFileSync(STATE, JSON.stringify(st, null, 1) + '\n'); }
    }
  }
  if (imsg) {
    if (st.lastIfrsDate === d || (st.lastIfrsTextDate === d && st.lastIfrsText === imsg)) { console.log('IFRS already posted for', d, '- skipping channel'); }
    else {
      const chi = await tg('sendMessage', { chat_id: CHANNEL_IFRS, text: imsg, parse_mode: 'HTML', disable_web_page_preview: true });
      if (!chi.ok) { console.error('IFRS CHANNEL POST FAILED (bot admin in @MahasabaBasata?):', JSON.stringify(chi)); channelPostFailed = true; }
      else { console.log('ifrs channel message id:', chi.result.message_id); st.lastIfrsChannelMsgId = chi.result.message_id; st.lastIfrsDate = d; st.lastIfrsTextDate = d; st.lastIfrsText = imsg; writeFileSync(STATE, JSON.stringify(st, null, 1) + '\n'); }
    }
  }

  // 4) DM subscribers (both questions; skipped in --ifrs-only to avoid re-messaging)
  if (!IFRS_ONLY && st.lastSocpaDate === d && st.lastDmDate === d) console.log('DMs already sent for', d, '- skipping');
  else if (!IFRS_ONLY) for (const id of st.subs) {
    const r = await tg('sendMessage', { chat_id: id, text: msg, parse_mode: 'HTML', disable_web_page_preview: true });
    if (!r.ok) console.error('DM failed for', id, JSON.stringify(r));
    if (imsg) { const r2 = await tg('sendMessage', { chat_id: id, text: imsg, parse_mode: 'HTML', disable_web_page_preview: true }); if (!r2.ok) console.error('IFRS DM failed for', id, JSON.stringify(r2)); }
    st.lastDmDate = d; writeFileSync(STATE, JSON.stringify(st, null, 1) + '\n');
  }
  console.log('done', d);
  if (channelPostFailed) {
    console.error('one or more channel posts were not completed; failed channel dates remain unchanged in state');
    process.exitCode = 1;
  }
}
main().catch(e => { console.error(e); process.exit(1); });
