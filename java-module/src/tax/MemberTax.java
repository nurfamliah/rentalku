package tax;

import interfaces.ITaxCalculator;

public class MemberTax implements ITaxCalculator {
    public double hitungPotongan(double total) {
        return total * 0.05;
    }

    public String namaAturan() {
        return "Member (potongan 5%)";
    }
}
