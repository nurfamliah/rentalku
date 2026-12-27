package notification;

import interfaces.INotificationService;

public class WhatsAppNotification implements INotificationService {
    public void kirim(String pesan) {
        System.out.println("[WHATSAPP - simulasi] " + pesan);
    }
}
