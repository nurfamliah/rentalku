// Interaksi bersama untuk semua halaman
(() => {
  // Menu lipat untuk layar kecil + penanda halaman aktif
  const nav = document.querySelector("nav");
  const tombolMenu = document.getElementById("tombol-menu");
  tombolMenu.addEventListener("click", () => {
    const terbuka = nav.classList.toggle("terbuka");
    tombolMenu.setAttribute("aria-expanded", terbuka);
  });
  nav.querySelectorAll("a").forEach((a) => {
    if (a.getAttribute("href") === location.pathname) a.setAttribute("aria-current", "page");
  });

  // Kotak cari di setiap tabel + label kolom untuk tampilan HP
  const kataAwal = new URLSearchParams(location.search).get("q") || "";
  document.querySelectorAll("main table").forEach((tabel) => {
    const judul = [...tabel.tHead.rows[0].cells].map((th) => th.textContent);
    const isi = tabel.tBodies[0];
    const cari = document.createElement("input");
    cari.type = "search";
    cari.className = "cari";
    cari.placeholder = "Cari di tabel...";
    cari.setAttribute("aria-label", "Cari di tabel");
    cari.value = kataAwal;
    const kosong = document.createElement("p");
    kosong.textContent = "Data tidak ditemukan.";
    kosong.hidden = true;
    tabel.before(cari);
    tabel.after(kosong);

    const rapikan = () => {
      const kata = cari.value.trim().toLowerCase();
      let tampil = 0;
      for (const tr of isi.rows) {
        [...tr.cells].forEach((td, i) => {
          if (td.colSpan === 1) td.dataset.label = judul[i];
        });
        const teks = [...tr.cells].map((td) => td.textContent).join(" ").toLowerCase();
        tr.hidden = !teks.includes(kata);
        if (!tr.hidden) tampil++;
      }
      kosong.hidden = !kata || tampil > 0;
    };
    cari.addEventListener("input", rapikan);
    new MutationObserver(rapikan).observe(isi, { childList: true });
    rapikan();
  });

  // Angka dashboard menghitung naik
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  document.querySelectorAll("[data-hitung]").forEach((b) => {
    const akhir = Number(b.dataset.hitung);
    const awalan = b.dataset.awalan || "";
    const mulai = performance.now();
    const gerak = (waktu) => {
      const p = Math.max(0, Math.min((waktu - mulai) / 700, 1));
      b.textContent = awalan + Math.round(akhir * p).toLocaleString("id-ID");
      if (p < 1) requestAnimationFrame(gerak);
    };
    requestAnimationFrame(gerak);
  });
})();
