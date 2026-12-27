package printer;

import interfaces.IReportGenerator;
import java.util.Locale;
import processor.Transaksi;

/** Hanya mengurus pembuatan dan pencetakan nota. */
public class ReportPrinter implements IReportGenerator {
    public String buatLaporan(Transaksi t) {
        return String.format(Locale.forLanguageTag("id-ID"),
                "%s | %d hari | %s | subtotal Rp%,.0f | potongan Rp%,.0f | total Rp%,.0f",
                t.kendaraan(), t.lamaHari(), t.aturan(),
                t.subtotal(), t.potongan(), t.total());
    }

    public void cetak(Transaksi transaksi) {
        System.out.println(buatLaporan(transaksi));
    }
}
