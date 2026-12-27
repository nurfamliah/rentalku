async function muat() {
  const data = await api("/api/kendaraan");
  el("data").replaceChildren();
  for (const k of data) {
    buatBaris(el("data"), [k.id, k.nama, k.jenis, rupiah(k.harga_per_hari), k.jumlah_unit], [
      ["Detail", async () => tampilDetail(await api(`/api/kendaraan/${k.id}`))],
      ["Ubah", async () => {
        el("id").value = k.id;
        el("nama").value = k.nama;
        el("jenis").value = k.jenis;
        el("harga").value = k.harga_per_hari;
        el("unit").value = k.jumlah_unit;
        window.scrollTo(0, 0);
      }],
      ["Hapus", async () => {
        if (!confirm(`Hapus ${k.nama}?`)) return;
        await api(`/api/kendaraan/${k.id}`, "DELETE");
        tampilPesan("Kendaraan dihapus");
        await muat();
      }],
    ]);
  }
}

el("form").addEventListener("reset", () => (el("id").value = ""));

el("form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const id = el("id").value;
  const body = {
    nama: el("nama").value,
    jenis: el("jenis").value,
    harga_per_hari: Number(el("harga").value),
    jumlah_unit: Number(el("unit").value),
  };
  try {
    await api(id ? `/api/kendaraan/${id}` : "/api/kendaraan", id ? "PUT" : "POST", body);
    el("form").reset();
    tampilPesan("Data tersimpan");
    await muat();
  } catch (error) {
    tampilPesan(error.message);
  }
});

muat().catch((e) => tampilPesan(e.message));
