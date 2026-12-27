async function muatData() {
  const status = document.getElementById("status");
  // /csr?gagal=1 dipakai untuk menguji penanganan error
  const gagal = new URLSearchParams(location.search).has("gagal");
  try {
    const respons = await fetch(gagal ? "/api/tidak-ada" : "/api/kendaraan");
    if (!respons.ok) throw new Error("HTTP " + respons.status);
    const data = await respons.json();
    const tbody = document.getElementById("data");
    for (const k of data) {
      const tr = tbody.insertRow();
      const harga = "Rp" + k.harga_per_hari.toLocaleString("id-ID");
      for (const nilai of [k.id, k.nama, k.jenis, harga, k.jumlah_unit]) {
        tr.insertCell().textContent = nilai;
      }
    }
    status.textContent = "Data diambil di browser.";
  } catch (error) {
    status.textContent = "Gagal memuat data: " + error.message;
  }
}

muatData();
