package processor;

import interfaces.INotificationService;
import interfaces.ITaxCalculator;

/** Hanya mengurus logika transaksi, bergantung pada abstraksi (DIP). */
public class RentalProcessor {
    private final ITaxCalculator calculator;
    private final INotificationService notifikasi;

    // Constructor injection
    public RentalProcessor(ITaxCalculator calculator, INotificationService notifikasi) {
        this.calculator = calculator;
        this.notifikasi = notifikasi;
    }

    public Transaksi proses(String kendaraan, double hargaPerHari, int lamaHari) {
        if (hargaPerHari <= 0 || lamaHari < 1 || lamaHari > 30) {
            throw new IllegalArgumentException("Harga harus > 0 dan lama sewa 1-30 hari");
        }
        double subtotal = hargaPerHari * lamaHari;
        double potongan = calculator.hitungPotongan(subtotal);
        Transaksi transaksi = new Transaksi(kendaraan, lamaHari, subtotal,
                potongan, subtotal - potongan, calculator.namaAturan());
        notifikasi.kirim("Sewa " + kendaraan + " berhasil diproses");
        return transaksi;
    }
}
