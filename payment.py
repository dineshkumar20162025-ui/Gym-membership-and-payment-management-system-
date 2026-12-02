function pay(mId, planKey, amount, method, date, note, settle, disc) {
  const m = mem(mId);
  amount = +amount;
  m.due = m.due || 0;
  if (m.cancelled && !settle) { m.cancelled = ''; m.expiry = ''; }   // renewal reactivates

  if (settle) {
    m.due = Math.max(0, m.due - amount);               // only clears an old balance
  } else {
    const base = (m.expiry && m.expiry > date) ? m.expiry : date; // no days lost on early renewal
    m.expiry = addM(base, PLANS[planKey].mo);
    m.plan = planKey;
    const fee = Math.round(PLANS[planKey].p * (1 - (disc || 0) / 100));
    m.due += Math.max(0, fee - amount);                // unpaid part becomes balance due
  }
  S.pays.push({
    id: uid(),
    inv: 'INV-' + String(S.seq = (S.seq || 0) + 1).padStart(4, '0'),   // automatic invoice number
    member: mId, plan: planKey, amount, method, date,
    note: note || '', settle: !!settle, disc: settle ? 0 : (disc || 0),
    until: settle ? '' : m.expiry
  });
}