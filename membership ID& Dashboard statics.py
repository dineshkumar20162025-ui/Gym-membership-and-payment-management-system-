S.members.forEach(m => {
  if (!m.mid) m.mid = 'GYM-' + String(++S.mseq).padStart(4, '0');   // membership ID
});

const act = cnt(['active', 'soon']);                   // active memberships
const exp = cnt(['expired', 'none']);                  // expired memberships
const attToday = new Set(S.att.filter(a => a.date === t).map(a => a.member)).size;
const rev = S.pays.filter(p => p.date.startsWith(mo)).reduce((a, p) => a + p.amount, 0)
          - S.refunds.filter(r => r.date.startsWith(mo)).reduce((a, r) => a + r.amount, 0);
const pending = S.members.filter(m => m.due > 0 || ['expired', 'none', 'soon'].includes(status(m)[0]));