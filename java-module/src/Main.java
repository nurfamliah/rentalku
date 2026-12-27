import interfaces.IDataExporter;
import interfaces.IReportGenerator;
import interfaces.ITaxCalculator;
import java.io.IOException;
import java.util.List;
import notification.EmailNotification;
import notification.WhatsAppNotification;
import printer.ReportPrinter;
import processor.RentalProcessor;
import processor.Transaksi;
import storage.FileStorage;
import tax.CorporateTax;
import tax.MemberTax;
import tax.WeekendTax;

public class Main {
    public static void main(String[] args) throws IOException {
        System.out.println("=== SRP: proses, cetak, dan simpan dipisah ===");
        RentalProcessor processor =
                new RentalProcessor(new MemberTax(), new EmailNotification());
        Transaksi transaksi = processor.proses("Toyota Avanza", 350000, 3);
        ReportPrinter printer = new ReportPrinter();
        printer.cetak(transaksi);
        FileStorage storage = new FileStorage("../out/nota.txt");
        storage.ekspor(printer.buatLaporan(transaksi));
        System.out.println("Nota disimpan ke ../out/nota.txt");

        System.out.println("\n=== OCP: WeekendTax ditambah tanpa mengubah processor ===");
        printer.cetak(new RentalProcessor(new WeekendTax(), new EmailNotification())
                .proses("Toyota Avanza", 350000, 3));

        System.out.println("\n=== LSP dan polymorphism: kode pemanggil sama ===");
        List<ITaxCalculator> daftar =
                List.of(new MemberTax(), new CorporateTax(), new WeekendTax());
        for (ITaxCalculator aturan : daftar) {
            Transaksi hasil = new RentalProcessor(aturan, new EmailNotification())
                    .proses("Honda Beat", 80000, 2);
            printer.cetak(hasil);
            boolean sesuai = hasil.potongan() >= 0 && hasil.potongan() <= hasil.subtotal();
            System.out.println("Kontrak terpenuhi: " + sesuai);
        }

        System.out.println("\n=== ISP: dua interface kecil ===");
        IReportGenerator pembuat = new ReportPrinter();
        IDataExporter pengekspor = new FileStorage("../out/nota.txt");
        pengekspor.ekspor(pembuat.buatLaporan(transaksi));
        System.out.println("IReportGenerator membuat, IDataExporter mengekspor");

        System.out.println("\n=== DIP dan constructor injection: ganti layanan ===");
        new RentalProcessor(new MemberTax(), new EmailNotification())
                .proses("Honda Beat", 80000, 1);
        new RentalProcessor(new MemberTax(), new WhatsAppNotification())
                .proses("Honda Beat", 80000, 1);

        System.out.println("\n=== Validasi input ===");
        try {
            processor.proses("Honda Beat", 80000, 0);
        } catch (IllegalArgumentException error) {
            System.out.println("Ditolak: " + error.getMessage());
        }
    }
}
