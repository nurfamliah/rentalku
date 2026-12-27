package notification;

import interfaces.INotificationService;

public class EmailNotification implements INotificationService {
    public void kirim(String pesan) {
        System.out.println("[EMAIL - simulasi] " + pesan);
    }
}
