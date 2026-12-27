const el = (id) => document.getElementById(id);
let socket;
let aktif = true; // false saat halaman ditinggalkan

// Satu id untuk satu tab, tetap sama walaupun di-refresh
let idTab = sessionStorage.getItem("idTab");
if (!idTab) {
  idTab = Math.random().toString(36).slice(2);
  sessionStorage.setItem("idTab", idTab);
}

function sambungkan() {
  const skema = location.protocol === "https:" ? "wss" : "ws";
  socket = new WebSocket(`${skema}://${location.host}/ws/monitor?tab=${idTab}`);
  const koneksi = socket;

  socket.onopen = () => (el("status").textContent = "Terhubung");

  socket.onclose = () => {
    if (!aktif || koneksi !== socket) return;
    el("status").textContent = "Terputus, mencoba lagi...";
    setTimeout(sambungkan, 3000);
  };

  socket.onmessage = (event) => {
    const data = JSON.parse(event.data);
    const baris = `[${data.waktu}] ${data.pesan}`;
    el("online").textContent = data.online;

    if (data.jenis === "push") {
      el("push").textContent = baris;
      el("unit").textContent = data.ringkasan.unit_tersedia;
      el("aktif").textContent = data.ringkasan.sewa_aktif;
      return;
    }

    const item = document.createElement("li");
    item.textContent = baris;
    el("riwayat").prepend(item);
  };
}

el("form").addEventListener("submit", (event) => {
  event.preventDefault();
  if (socket.readyState === WebSocket.OPEN) {
    socket.send(el("teks").value);
    el("teks").value = "";
  }
});

// Putuskan koneksi saat pindah halaman, sambungkan lagi jika kembali (tombol Back)
window.addEventListener("pagehide", () => {
  aktif = false;
  socket.close();
});
window.addEventListener("pageshow", (event) => {
  if (!event.persisted) return;
  aktif = true;
  sambungkan();
});

sambungkan();
