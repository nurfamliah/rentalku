package interfaces;

import processor.Transaksi;

public interface IReportGenerator {
    String buatLaporan(Transaksi transaksi);
}
