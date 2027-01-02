(() => {
  'use strict';
  const words = {
    th: {
      title: 'ได้เลย ให้ใครทำดี', own: 'คำสั่งของคุณ', close: 'ปิด',
      full: 'เปิดพร้อมข้อความ', paste: 'คัดลอกให้ ไปกดวาง', copy: 'คัดลอกอย่างเดียว',
      copysub: 'ข้อความจะไม่ไปกับลิงก์และไม่ค้างในประวัติเว็บ',
      see: 'ดูข้อความเต็มที่จะส่ง', tip: 'ยังไม่มีบัญชีไหน ลอง ChatGPT ก่อน อาจไม่ต้องสมัคร',
      opened: 'เปิด {app} ให้แล้ว รอสักครู่ ข้อความจะขึ้นเอง ถ้ายังว่าง ค่อย{hold}แล้วเลือกวาง',
      pasted: 'คัดลอกแล้ว ไปที่ช่องแชต {app} {hold}แล้วเลือกวาง',
      copied: 'คัดลอกแล้ว ไปวางในแอป AI ที่ใช้ได้เลย',
      fail: 'คัดลอกไม่ได้ เลือกข้อความเต็มไว้ให้แล้ว {hold}แล้วเลือกคัดลอก',
      hold: ['คลิกขวา', 'กดค้าง'],
      tail: 'คิดให้ละเอียดก่อนตอบ ทำตามที่ฉันขอให้ดีแบบคนที่ทำเรื่องนี้เป็นอาชีพ ฉันไม่ได้อยู่ในวงการนี้ อ่านบนมือถือ และจะหยิบไปใช้เลย ถ้ามีเรื่องที่ฉันน่าจะไม่รู้แต่ควรรู้ในกรณีนี้ บอกท้ายสุดสั้น ๆ'
    },
    en: {
      title: 'Who should do it?', own: 'Your order', close: 'Close',
      full: 'with your text', paste: 'you paste it', copy: 'Just copy',
      copysub: 'Keeps your text out of the link and browser history',
      see: 'See the full text it sends', tip: 'No account yet? Try ChatGPT first. You may not need to sign up.',
      opened: '{app} is open. Give it a few seconds to fill in your text. If it stays empty, {hold} and choose Paste.',
      pasted: 'Copied. Go to the chat box in {app}, {hold} and choose Paste.',
      copied: 'Copied. Paste it into the AI app you use.',
      fail: 'Could not copy. The full text is selected for you, {hold} and choose Copy.',
      hold: ['right-click it', 'hold it'],
      tail: 'Think it through before you answer. Do what I asked as well as someone who does this for a living. I am not from this field, I read on a phone and I will use the result as it is. If there is something I probably do not know but should in this case, say it briefly at the end.'
    },
    zh: {
      title: '好的，交给谁来做？', own: '你的要求', close: '关闭',
      full: '带着文字打开', paste: '自己粘贴', copy: '只复制',
      copysub: '文字不会进入链接和浏览记录',
      see: '查看将发送的全文', tip: '还没有账号？先试试 ChatGPT，可能不用注册。',
      opened: '{app} 已打开，稍等几秒，文字会自动出现。如果还是空的，{hold}，再选粘贴。',
      pasted: '已复制。到 {app} 的输入框里{hold}，再选粘贴。',
      copied: '已复制，粘贴到你常用的 AI 里就行。',
      fail: '复制没成功，全文已经帮你选中，{hold}，再选复制。',
      hold: ['点右键', '长按'],
      tail: '请想清楚再回答。像专门做这一行的人那样，把我要的事做好。我不是这一行的，会在手机上看，拿到就直接用。如果有我可能不知道、但在这件事上应该知道的，最后简短告诉我。'
    }
  };
  // shortcut: a word list can miss sensitive text, use copy-only if every case must stay out of links.
  const HUSH = new RegExp([
    String.raw`หมอ(?![นก])|แพทย์|พยาบาล|ป่วย|ไข้|โรค|อาการ|ปวด|เจ็บ|บวม|อักเสบ|ติดเชื้อ|เลือด(?!หมู)|ความดัน|เบาหวาน|มะเร็ง|ผ่าตัด|ผื่น|ภูมิแพ้|แพ้(?:ยา|ท้อง|อาหาร)|เวียนหัว|ไมเกรน|คลื่นไส้|อาเจียน|น้ำมูก|ใจสั่น|หายใจไม่|แน่นหน้าอก|ตัวร้อน|ตุ่ม(?:แดง|ใส)|เต้านม`,
    String.raw`ท้อง(?:เสีย|ผูก|ได้| ?\d)|ครรภ์|แท้ง|ประจำเดือน|เมนส์|เพศสัมพันธ์|ซึมเศร้า|แพนิค|นอนไม่หลับ|ฆ่าตัวตาย|อยากตาย|ไม่อยากอยู่|ทำร้ายตัวเอง|วัคซีน|เอดส์|เภสัช|กรดไหลย้อน|สโตรก|(?:กิน|ทาน|ฉีด|เม็ด)ยา|ยา(?:แก้|คุม|นอนหลับ|พารา|ความดัน)`,
    String.raw`\b(?:doctors?|nurses?|hospital|stroke|x-?rays?|symptoms?|pain(?:s|ful|killers?)?|(?:head|stomach|tooth|back|ear|belly) ?aches?|hurts?|sick(?:ness)?|illness|fever|cough\w*|rash|dizz\w*|nause\w*|vomit\w*|throwing up|diarrh\w*|bleed\w*|blood|migraines?|allerg\w*|asthma|pills?|meds|medicines?|medications?` +
    String.raw`|antibiotics?|prescri\w*|vaccin\w*|surgery|injur\w*|pregnan\w*|miscarr\w*|abortion|my period|menopause|depress\w*|anxi\w*|insomnia|can.?t sleep|lump|panic attacks?|cancer|diabet\w*|hiv|therap\w*|diagnos\w*|diseases?|infect\w*|suicid\w*|kill myself|self-harm)\b`,
    String.raw`(?!(?:0[ \u00a0()./\u2010-\u2014-]{0,3}){9})[\d\u0e50-\u0e59\uff10-\uff19](?:[ \u00a0()./\u2010-\u2014-]{0,3}[\d\u0e50-\u0e59\uff10-\uff19]){8,}`,
    String.raw`\S@\S+\.\w`,
    '医[生院师疗]|醫[生院師療]|护士|護士|健康|病|症|疼|痛|发烧|發燒|发热|發熱|感冒|咳嗽|感染|炎症|发炎|發炎|肿|腫|血|癌|手术|手術|药|藥|疫苗|过敏|過敏|皮疹|头晕|頭暈|恶心|噁心|呕吐|嘔吐|腹泻|腹瀉|便秘|哮喘|呼吸困难|呼吸困難|胸闷|胸悶|心悸|受伤|受傷|怀孕|懷孕|妊娠|流产|流產|月经|月經|经期|經期|更年期|性行为|性行為|抑郁|抑鬱|忧郁|憂鬱|焦虑|焦慮|惊恐|驚恐|失眠|自杀|自殺|自残|自殘|自伤|自傷|想死|艾滋|爱滋|愛滋|诊断|診斷|治疗|治療'
  ].join('|'), 'i');
  const apps = { ChatGPT: 'https://chatgpt.com/', Claude: 'https://claude.ai/new', Gemini: 'https://gemini.google.com/app' };
  const line = /\bLine\//.test(navigator.userAgent);
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let sheet, source, edit, preview, details, status, title, close, picture, copy, sub, tip, see, w;
  const STILL = '/skill-reflex/sati-happy.webp';
  let clip = '/skill-reflex/sati-go.avif', revision = 0;
  const links = [];
  function add(parent, tag, name, text = '') {
    const node = document.createElement(tag);
    node.className = 'ask-' + name;
    node.textContent = text;
    parent.append(node);
    return node;
  }
  function build() {
    add(document.head, 'style', 'style', `
      .ask-sheet{--bg:#FFFFFF;--ink:#141821;--muted:#515B70;--btn:#2455E6;--on:#FFFFFF;--line:#DCE0EA;
        position:fixed;inset:auto 0 0;margin:0 auto;padding:0;border:0;border-radius:28px 28px 0 0;
        width:100%;max-width:100%;max-height:calc(100vh - 22px);max-height:calc(100dvh - 22px);
        overflow:auto;overscroll-behavior:contain;background:var(--bg);color:var(--ink);font:inherit}
      .ask-sheet::backdrop{background:rgb(0 0 0 / .45)}
      .ask-sheet[open]{animation:ask-in 320ms cubic-bezier(.2,.9,.25,1)}
      @keyframes ask-in{from{transform:translateY(100%)}to{transform:translateY(0)}}
      .ask-body{padding:18px 18px calc(20px + env(safe-area-inset-bottom));text-align:center}
      .ask-head{display:flex;align-items:center;gap:14px;margin-bottom:14px}
      .ask-picture{width:76px;height:auto}.ask-title{flex:1;text-align:start;font:700 24px/1.3 var(--head,inherit);font-family:var(--head,inherit);margin:0}
      .ask-sheet button,.ask-app{font:inherit;cursor:pointer;border:0;background:none;color:inherit;padding:0}
      .ask-close{width:44px;height:44px;flex:none;font-size:22px!important}
      .ask-edit,.ask-preview{display:block;box-sizing:border-box;width:100%;padding:12px;border-radius:18px;
        background:var(--bg);color:var(--ink);border:1px solid var(--line);font:inherit;font-size:17px;resize:vertical}
      .ask-apps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin:14px 0 8px}
      .ask-app{display:flex;flex-direction:column;justify-content:center;min-height:64px;border-radius:18px;
        background:var(--btn);color:var(--on);font-size:17px;font-weight:700;text-decoration:none;overflow-wrap:anywhere}
      .ask-app small,.ask-sub,.ask-tip{display:block;font-size:14px;font-weight:400;line-height:1.4}
      .ask-sheet .ask-copy{width:100%;min-height:48px;color:var(--btn);font-weight:700}.ask-sub,.ask-tip,.ask-see{color:var(--muted)}
      .ask-status{font-size:16px;line-height:1.5}.ask-tip{margin:12px 0}.ask-see{cursor:pointer;padding:10px}
      .ask-sheet :focus-visible{outline:3px solid var(--btn);outline-offset:3px}
      .ask-temp{position:fixed;top:0;left:0;opacity:0;font-size:16px}
      @media(min-width:760px){.ask-sheet{inset:0;margin:auto;max-width:560px;border-radius:28px}}
      @media(prefers-reduced-motion:reduce){.ask-sheet[open]{animation:none}}
      @media(prefers-color-scheme:dark){.ask-sheet{--bg:#141821;--ink:#F2F4FA;--muted:#B4BCCD;--btn:#8FB0FF;--on:#0B1020;--line:#323A4C}}
    `);
    sheet = add(document.body, 'dialog', 'sheet');
    const body = add(sheet, 'div', 'body'), head = add(body, 'div', 'head');
    picture = add(head, 'img', 'picture');
    picture.alt = '';
    picture.onerror = () => { if (clip !== STILL) picture.src = clip = STILL; };
    title = add(head, 'h2', 'title');
    close = add(head, 'button', 'close', '✕');
    close.autofocus = true;
    close.onclick = () => sheet.close();
    edit = add(body, 'textarea', 'edit');
    edit.rows = 3;
    edit.oninput = () => { source.value = edit.value; refresh(); };
    const row = add(body, 'div', 'apps');
    for (const app of Object.keys(apps)) {
      const link = add(row, 'a', 'app', app + ' ');
      link.target = '_blank';
      link.rel = 'noopener noreferrer';
      link.onclick = event => send(event, app);
      links.push({ app, link, hint: add(link, 'small', 'hint') });
    }
    copy = add(body, 'button', 'copy');
    copy.onclick = event => send(event);
    sub = add(body, 'div', 'sub');
    status = add(body, 'div', 'status');
    status.setAttribute('role', 'status');
    tip = add(body, 'p', 'tip');
    details = add(body, 'details', 'details');
    see = add(details, 'summary', 'see');
    preview = add(details, 'textarea', 'preview');
    preview.readOnly = true;
    preview.rows = 6;
    sheet.onclick = event => { if (event.target === sheet) sheet.close(); };
    sheet.onclose = () => {
      revision++;
      if (location.hash === '#go') history.back();
    };
    window.addEventListener('hashchange', () => { if (sheet.open && location.hash !== '#go') sheet.close(); });
  }
  function refresh() {
    revision++;
    status.textContent = '';
    const text = edit.value.trim();
    preview.value = text ? text + '\n\n' + w.tail : '';
    let encoded = '';
    if (text && !HUSH.test(text)) {
      try { encoded = encodeURIComponent(preview.value); } catch { encoded = ''; }
    }
    for (const { app, link, hint } of links) {
      const full = app !== 'Gemini' && encoded && encoded.length < 4000;
      const query = full ? '?q=' + encoded : '';
      link.href = apps[app] + query + (line ? (query ? '&' : '?') + 'openExternalBrowser=1' : '');
      hint.textContent = full ? w.full : w.paste;
    }
  }
  async function send(event, app) {
    const text = preview.value, id = ++revision;
    if (!text) { event.preventDefault(); edit.focus(); return; }
    const url = app && event.currentTarget.href, full = url && url.includes('?q=');
    const hold = w.hold[Number(event.pointerType === 'touch' || (!event.pointerType && matchMedia('(pointer:coarse)').matches))];
    const temp = add(sheet, 'textarea', 'temp');
    temp.value = text;
    temp.inputMode = 'none';
    temp.select();
    temp.setSelectionRange(0, text.length);
    let ok = false;
    try { ok = document.execCommand('copy'); } catch { ok = false; }
    temp.remove();
    if (!ok) {
      if (!full) event.preventDefault();
      try { await navigator.clipboard.writeText(text); ok = true; } catch { ok = false; }
      if (id !== revision || !sheet.open || text !== preview.value) return;
      if (ok && url && !full) { location.href = url; return; } // a new tab after a wait is blocked on iPhone
    }
    if (!ok) { details.open = true; preview.focus(); preview.select(); preview.setSelectionRange(0, text.length); }
    const message = !ok ? w.fail : !app ? w.copied : full ? w.opened : w.pasted;
    status.textContent = message.replace('{app}', app || '').replace('{hold}', hold);
  }
  window.askReady = true;
  if (location.hash === '#go') history.replaceState(null, '', location.pathname + location.search);
  for (const form of document.querySelectorAll('form[data-ask]')) {
    const field = form.querySelector('textarea');
    field.addEventListener('keydown', event => {
      if (event.key !== 'Enter' || event.shiftKey || event.isComposing || event.keyCode === 229) return;
      event.preventDefault();
      form.requestSubmit();
    });
    form.addEventListener('submit', event => {
      event.preventDefault();
      if (!field.value.trim()) { field.focus(); return; }
      if (!sheet) build();
      const lang = document.documentElement.lang.toLowerCase();
      w = lang.startsWith('zh') ? words.zh : lang.startsWith('th') ? words.th : words.en;
      source = field;
      edit.value = field.value;
      sheet.setAttribute('aria-label', title.textContent = w.title);
      close.setAttribute('aria-label', w.close);
      edit.setAttribute('aria-label', w.own);
      preview.setAttribute('aria-label', see.textContent = w.see);
      copy.textContent = w.copy;
      sub.textContent = w.copysub;
      tip.textContent = w.tip;
      details.open = false;
      picture.src = reduced.matches ? STILL : clip;
      refresh();
      sheet.showModal();
      sheet.scrollTop = 0;
      location.hash = 'go';
    });
  }
})();