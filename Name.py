const PLANS = {
  m1:  { n: 'Monthly',     mo: 1,  p: 1000 },
  m3:  { n: 'Quarterly',   mo: 3,  p: 2700 },
  m6:  { n: 'Half-yearly', mo: 6,  p: 5000 },
  m12: { n: 'Annual',      mo: 12, p: 9000 }
};

let S = { members: [], pays: [], att: [], trainers: [], sessions: [],
          sal: [], refunds: [], machines: [], offers: [], gallery: [] };

try { const r = localStorage.getItem('ironledger-v1'); if (r) S = JSON.parse(r); } catch (e) {}
const save = () => { try { localStorage.setItem('ironledger-v1', JSON.stringify(S)); } catch (e) {} };