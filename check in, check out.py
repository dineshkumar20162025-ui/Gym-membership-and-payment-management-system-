function scan(code) {
  code = String(code).trim().replace(/^GYM:/, '');
  const m = S.members.find(x => x.id === code || (x.mid || '') === code.toUpperCase());
  if (!m) { toast('No member found'); return; }

  const t = today();
  const open = S.att.find(a => a.member === m.id && a.date === t && !a.out);
  if (open) {
    open.out = nowT();                                  // second scan = exit
  } else {
    if (!['active', 'soon'].includes(status(m)[0]) && !confirm('Membership not active. Allow entry?')) return;
    S.att.push({ id: uid(), member: m.id, date: t, in: nowT(), out: '' });
  }
  save(); render();
}