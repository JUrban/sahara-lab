(() => {
  "use strict";
  const byId = id => document.getElementById(id);
  const [term, access, page, card] = ["Term","Access","Page","Card"].map(k => byId("evidence"+k));
  const all = Array.from(document.querySelectorAll(".audit"));
  const norm = value => value.toLowerCase().normalize("NFKD").replace(/\p{M}+/gu,"");
  const haystack = all.map(r => norm(r.textContent));
  const has = (values, field) => field.validity.valid && (!field.value || values.split(" ").includes(String(Number(field.value))));
  function update() {
    const query = norm(term.value.trim());
    let total = 0;
    all.forEach((r,i) => {
      const d = r.dataset;
      const matches = /^#?\d{1,2}$/.test(query) ? +d.n === Number(query.replace("#","")) : query.split(/\s+/).every(q => haystack[i].includes(q));
      r.hidden = !(matches && (!access.value || d.access === access.value) && has(d.pages,page) && has(d.cards,card));
      if (!r.hidden) ++total;
    });
    const hint = card.value ? " Card links exclude page background and untested ideas." : "";
    byId("evidenceCount").textContent = total + " of " + all.length + " references." + hint;
  }
  function reset() {
    term.value = access.value = page.value = card.value = "";
    update();
  }
  function anchor() {
    const id = location.hash.slice(1);
    if (!/^source-\d+$/.test(id)) return;
    const r = byId(id);
    if (r && r.hidden) {
      reset();
      r.scrollIntoView();
    }
  }
  [term,access,page,card].forEach(f => f.addEventListener("input",update));
  byId("clearEvidence").addEventListener("click",reset);
  window.addEventListener("hashchange",anchor);
  byId("auditControls").hidden = false;
  update();
  anchor();
})();
