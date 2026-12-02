const max = p.amount - rf(p.id);                       // rf() = already refunded amount
const x = +v.amount;
if (!(x > 0 && x <= max)) { toast('Enter an amount up to ' + inr(max)); return; }

S.refunds.push({ id: uid(), pay: p.id, member: p.member, amount: x, date: today(), reason: v.reason });
if (v.cut && m.expiry) m.expiry = addM(m.expiry, -PLANS[p.plan].mo);   // cancel the period bought