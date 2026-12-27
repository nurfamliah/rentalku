package storage;

import interfaces.IDataExporter;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;

/** Hanya mengurus penyimpanan ke berkas. */
public class FileStorage implements IDataExporter {
    private final Path berkas;

    public FileStorage(String namaBerkas) {
        this.berkas = Path.of(namaBerkas).toAbsolutePath();
    }

    public void ekspor(String isi) throws IOException {
        Files.createDirectories(berkas.getParent());
        Files.writeString(berkas, isi + System.lineSeparator(),
                StandardOpenOption.CREATE, StandardOpenOption.APPEND);
    }
}
