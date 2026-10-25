import { useState, useEffect } from 'react';

export default function AppointmentModal({ isOpen, onClose, initialService }) {
    const [name, setName] = useState('');
    const [phone, setPhone] = useState('');
    const [service, setService] = useState('Неврология');
    const [date, setDate] = useState('');
    const [errors, setErrors] = useState({ name: '', phone: '' });
    const [isSuccess, setIsSuccess] = useState(false);

    // Эффект для управления состоянием при открытии/закрытии
    useEffect(() => {
        if (isOpen) {
            // При открытии сбрасываем форму и ставим выбранную услугу
            setName('');
            setPhone('');
            setService(initialService || 'Неврология');
            setDate('');
            setErrors({ name: '', phone: '' });
            setIsSuccess(false);
            document.body.style.overflow = 'hidden'; // Блокируем скролл
        } else {
            document.body.style.overflow = ''; // Возвращаем скролл
        }

        // Обработка нажатия Esc
        const handleKeyDown = (e) => {
            if (e.key === 'Escape' && isOpen) onClose();
        };
        document.addEventListener('keydown', handleKeyDown);
        return () => document.removeEventListener('keydown', handleKeyDown);
    }, [isOpen, initialService, onClose]);

    if (!isOpen) return null;

    const today = new Date().toISOString().split('T')[0];

    const handleSubmit = (e) => {
        e.preventDefault();
        let isValid = true;
        const newErrors = { name: '', phone: '' };

        // Валидация имени
        const nameRegex = /^[А-Яа-яЁёA-Za-z\s\-]{2,}$/;
        if (!nameRegex.test(name.trim())) {
            newErrors.name = 'Введите имя (только буквы, от 2 символов)';
            isValid = false;
        }

        // Валидация телефона
        const phoneRegex = /^[\d\s\+\-\(\)]{10,}$/;
        if (!phoneRegex.test(phone.trim())) {
            newErrors.phone = 'Введите корректный номер телефона';
            isValid = false;
        }

        setErrors(newErrors);

        if (isValid) {
            setIsSuccess(true);
            console.log('Заявка:', { name, phone, service, date });

            // Авто-закрытие через 4 секунды
            setTimeout(() => {
                onClose();
            }, 4000);
        }
    };

    return (
        <div className="modal-overlay" onClick={(e) => {
            if (e.target.className === 'modal-overlay') onClose();
        }}>
            <div className="modal-window">
                <button className="modal-close" onClick={onClose}>&times;</button>

                {!isSuccess ? (
                    <>
                        <h2 className="modal-title">Запись на приём</h2>
                        <p className="modal-subtitle">Оставьте заявку — мы перезвоним в течение 15 минут</p>

                        <form className="modal-form" onSubmit={handleSubmit} noValidate>
                            <div className="form-group">
                                <label htmlFor="patientName">Ваше имя *</label>
                                <input
                                    type="text"
                                    id="patientName"
                                    placeholder="Иван Иванов"
                                    value={name}
                                    onChange={(e) => {
                                        setName(e.target.value);
                                        if (errors.name) setErrors({ ...errors, name: '' });
                                    }}
                                    className={errors.name ? 'error' : ''}
                                />
                                {errors.name && <span className="form-error">{errors.name}</span>}
                            </div>

                            <div className="form-group">
                                <label htmlFor="patientPhone">Телефон *</label>
                                <input
                                    type="tel"
                                    id="patientPhone"
                                    placeholder="+7 (999) 123-45-67"
                                    value={phone}
                                    onChange={(e) => {
                                        setPhone(e.target.value);
                                        if (errors.phone) setErrors({ ...errors, phone: '' });
                                    }}
                                    className={errors.phone ? 'error' : ''}
                                />
                                {errors.phone && <span className="form-error">{errors.phone}</span>}
                            </div>

                            <div className="form-group">
                                <label htmlFor="patientService">Услуга</label>
                                <select
                                    id="patientService"
                                    value={service}
                                    onChange={(e) => setService(e.target.value)}
                                >
                                    <option value="Неврология">Неврология</option>
                                    <option value="Гинекология">Гинекология</option>
                                    <option value="Хирургия">Хирургия</option>
                                    <option value="Детская хирургия">Детская хирургия</option>
                                </select>
                            </div>

                            <div className="form-group">
                                <label htmlFor="patientDate">Желаемая дата</label>
                                <input
                                    type="date"
                                    id="patientDate"
                                    min={today}
                                    value={date}
                                    onChange={(e) => setDate(e.target.value)}
                                />
                            </div>

                            <button type="submit" className="modal-submit">Записаться</button>
                        </form>
                    </>
                ) : (
                    <div className="modal-success active">
                        <div className="success-icon">✅</div>
                        <h3>Спасибо за заявку!</h3>
                        <p>Спасибо, {name.split(' ')[0]}! Мы перезвоним вам в течение 15 минут.</p>
                    </div>
                )}
            </div>
        </div>
    );
}