package tax;

import interfaces.ITaxCalculator;

public class CorporateTax implements ITaxCalculator {
    public double hitungPotongan(double total) {
        return total * 0.025;
    }

    public String namaAturan() {
        return "Perusahaan (potongan 2,5%)";
    }
}
