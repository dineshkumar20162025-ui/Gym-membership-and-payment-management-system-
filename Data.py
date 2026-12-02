const today = () => iso(new Date());

const addM = (s, m) => {                 // add months, keep month-end valid
  const d = new Date(s + 'T00:00'), day = d.getDate();
  d.setMonth(d.getMonth() + m);
  if (d.getDate() !== day) d.setDate(0);
  return iso(d);
};

const diff = (a, b) =>                   // days between two dates
  Math.round((new Date(a + 'T00:00') - new Date(b + 'T00:00')) / 864e5);

function status(m) {
  if (m.cancelled) return ['cancelled', 'Cancelled'];
  if (m.frozen)    return ['frozen', 'Frozen since ' + fmt(m.frozen)];
  if (!m.expiry)   return ['none', 'No payment yet'];
  const d = diff(m.expiry, today());
  if (d < 0)  return ['expired', 'Expired ' + (-d) + 'd ago'];
  if (d <= 7) return ['soon', d === 0 ? 'Expires today' : 'Expires in ' + d + 'd'];
  return ['active', 'Active'];
}