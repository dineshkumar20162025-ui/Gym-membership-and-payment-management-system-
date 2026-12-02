if (m.frozen) {                                        // unfreeze
  const d = Math.max(0, diff(today(), m.frozen));
  if (m.expiry) m.expiry = addD(m.expiry, d);          // frozen days are added back
  m.frozen = '';
} else if (!m.expiry || m.expiry < today()) {
  toast('Only a running membership can be frozen');
} else {
  m.frozen = today();
}

if (m.cancelled) m.cancelled = '';                     // reactivate
else if (confirm('Cancel this membership?')) { m.cancelled = today(); m.frozen = ''; }