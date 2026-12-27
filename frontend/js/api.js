const el = (id) => document.getElementById(id);
const rupiah = (angka) => "Rp" + angka.toLocaleString("id-ID");

function tampilPesan(teks) {
  el("pesan").textContent = teks;
}

async function api(url, method = "GET", body) {
  const respons = await fetch(url, {
    method,
    headers: body ? { "Content-Type": "application/json" } : {},
    body: body ? JSON.stringify(body) : undefined,
  });
  const data = await respons.json();
  if (!respons.ok) {
    const pesan = data.pesan ||
      data.detail.map((d) => `${d.loc.at(-1)}: ${d.msg}`).join("; ");
    throw new Error(pesan);
  }
  return data;
}

function buatBaris(tbody, nilai, tombol) {
  const tr = tbody.insertRow();
  for (const isi of nilai) tr.insertCell().textContent = isi;
  const sel = tr.insertCell();
  for (const [label, aksi] of tombol) {
    const button = document.createElement("button");
    button.textContent = label;
    button.onclick = () => aksi().catch((e) => tampilPesan(e.message));
    sel.append(button);
  }
}

function tampilDetail(data) {
  const kotak = el("detail");
  kotak.hidden = false;
  kotak.replaceChildren();
  for (const [kunci, nilai] of Object.entries(data)) {
    const p = document.createElement("p");
    const isi = typeof nilai === "object" && nilai !== null
      ? Object.entries(nilai).map(([k, v]) => `${k}: ${v}`).join(" | ")
      : nilai;
    p.textContent = `${kunci}: ${isi}`;
    kotak.append(p);
  }
}
