package tax;

import interfaces.ITaxCalculator;

/** Implementasi tambahan (OCP): RentalProcessor tidak diubah. */
public class WeekendTax implements ITaxCalculator {
    public double hitungPotongan(double total) {
        return total * 0.10;
    }

    public String namaAturan() {
        return "Akhir pekan (potongan 10%)";
    }
}
