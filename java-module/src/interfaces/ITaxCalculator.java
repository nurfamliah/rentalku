package interfaces;

/** Kontrak: potongan harus berada antara 0 dan total. */
public interface ITaxCalculator {
    double hitungPotongan(double total);

    String namaAturan();
}
