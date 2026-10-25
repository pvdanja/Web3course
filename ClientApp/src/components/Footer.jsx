export default function Footer() {
    return (
        <footer id="info" className="home-footer">
            <div className="footer-item">
                <img src="/icons/address.svg" alt="Адрес" className="footer-icon" />
                <span>г. Москва, ул. Тверская, д. 12, стр. 1, 4 этаж, офис 412</span>
            </div>
            <div className="footer-item">
                <img src="/icons/calendar.svg" alt="Режим работы" className="footer-icon" />
                <span>Пн–Пт: 08:00 – 21:00 | Сб: 09:00 – 20:00 | Вс: 09:00 – 18:00</span>
            </div>
            <div className="footer-item footer-phone">
                <img src="/icons/phone.svg" alt="Телефон" className="footer-icon" />
                <span>+7 (999) 888-77-66</span>
            </div>
        </footer>
    );
}