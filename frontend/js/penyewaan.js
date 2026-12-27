async function muat() {
  const [kendaraan, sewa] = await Promise.all([api("/api/kendaraan"), api("/api/penyewaan")]);
  const nama = new Map(kendaraan.map((k) => [k.id, k.nama]));

  el("kendaraan").replaceChildren(
    ...kendaraan.map((k) => new Option(`${k.nama} (sisa ${k.jumlah_unit})`, k.id)));

  el("data").replaceChildren();
  for (const s of sewa) {
    const tombol = [["Detail", async () => tampilDetail(await api(`/api/penyewaan/${s.id}`))]];
    if (s.status === "AKTIF") {
      tombol.push(["Kembalikan", async () => {
        await api(`/api/penyewaan/${s.id}/kembali`, "POST");
        tampilPesan("Kendaraan dikembalikan");
        await muat();
      }]);
    }
    buatBaris(el("data"), [s.id, s.penyewa, nama.get(s.id_kendaraan) || "(dihapus)",
      s.lama_hari, rupiah(s.total_biaya), s.status], tombol);
  }
}

el("form").addEventListener("submit", async (event) => {
  event.preventDefault();
  try {
    await api("/api/penyewaan", "POST", {
      id_kendaraan: Number(el("kendaraan").value),
      nama: el("nama").value,
      nik: el("nik").value,
      lama_hari: Number(el("lama").value),
    });
    el("form").reset();
    tampilPesan("Penyewaan berhasil");
    await muat();
  } catch (error) {
    tampilPesan(error.message);
  }
});

muat().catch((e) => tampilPesan(e.message));
