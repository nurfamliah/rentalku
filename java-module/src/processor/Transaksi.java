package processor;

public record Transaksi(String kendaraan, int lamaHari, double subtotal,
                        double potongan, double total, String aturan) {
}
