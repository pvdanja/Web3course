import { useState, useEffect } from 'react';

export default function AppointmentModal({ isOpen, onClose, initialService }) {
    const [name, setName] = useState('');
    const [phone, setPhone] = useState('');
    const [serviceId, setServiceId] = useState('');
    const [services, setServices] = useState([]);
    const [date, setDate] = useState('');
    const [errors, setErrors] = useState({ name: '', phone: '', service: '', date: '' });
    const [isSuccess, setIsSuccess] = useState(false);
    const [isSubmitting, setIsSubmitting] = useState(false);

    // Fetch services for the dropdown
    useEffect(() => {
        fetch('/api/services')
            .then(res => res.json())
            .then(data => setServices(data))
            .catch(err => console.error('Error loading services:', err));
    }, []);

    // Reset form when modal opens/closes or service changes
    useEffect(() => {
        if (isOpen) {
            setName('');
            setPhone('');
            setDate('');
            setErrors({ name: '', phone: '', service: '', date: '' });
            setIsSuccess(false);
            setIsSubmitting(false);
            if (initialService) {
                setServiceId(initialService.id.toString());
            }
            document.body.style.overflow = 'hidden';
        } else {
            document.body.style.overflow = '';
        }

        const handleKeyDown = (e) => {
            if (e.key === 'Escape' && isOpen) onClose();
        };
        document.addEventListener('keydown', handleKeyDown);
        return () => document.removeEventListener('keydown', handleKeyDown);
    }, [isOpen, initialService, onClose]);

    if (!isOpen) return null;

    const today = new Date().toISOString().split('T')[0];

    const handleSubmit = async (e) => {
        e.preventDefault();
        let isValid = true;
        const newErrors = { name: '', phone: '', service: '', date: '' };

        const nameRegex = /^[А-Яа-яЁёA-Za-z\s\-]{2,}$/;
        if (!nameRegex.test(name.trim())) {
            newErrors.name = 'Введите имя (только буквы, от 2 символов)';
            isValid = false;
        }

        const phoneRegex = /^[\d\s\+\-\(\)]{10,}$/;
        if (!phoneRegex.test(phone.trim())) {
            newErrors.phone = 'Введите корректный номер телефона';
            isValid = false;
        }

        if (!serviceId) {
            newErrors.service = 'Выберите услугу';
            isValid = false;
        }

        if (!date) {
            newErrors.date = 'Выберите дату';
            isValid = false;
        }

        setErrors(newErrors);

        if (isValid) {
            setIsSubmitting(true);
            try {
                const response = await fetch('/api/appointments', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        name,
                        phone,
                        date: new Date(date).toISOString(),
                        serviceId: parseInt(serviceId)
                    })
                });

                if (response.ok) {
                    setIsSuccess(true);
                    setTimeout(() => {
                        onClose();
                    }, 4000);
                } else {
                    const errorData = await response.json();
                    alert('Ошибка при отправке: ' + (errorData.message || 'Неизвестная ошибка'));
                }
            } catch (error) {
                console.error('Submission error:', error);
                alert('Произошла ошибка при отправке запроса.');
            } finally {
                setIsSubmitting(false);
            }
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
                                    value={serviceId}
                                    onChange={(e) => {
                                        setServiceId(e.target.value);
                                        if (errors.service) setErrors({ ...errors, service: '' });
                                    }}
                                    className={errors.service ? 'error' : ''}
                                >
                                    <option value="">-- Выберите услугу --</option>
                                    {services.map(s => (
                                        <option key={s.id} value={s.id}>{s.title}</option>
                                    ))}
                                </select>
                                {errors.service && <span className="form-error">{errors.service}</span>}
                            </div>

                            <div className="form-group">
                                <label htmlFor="patientDate">Желаемая дата *</label>
                                <input
                                    type="date"
                                    id="patientDate"
                                    min={today}
                                    value={date}
                                    onChange={(e) => {
                                        setDate(e.target.value);
                                        if (errors.date) setErrors({ ...errors, date: '' });
                                    }}
                                    className={errors.date ? 'error' : ''}
                                />
                                {errors.date && <span className="form-error">{errors.date}</span>}
                            </div>

                            <button
                                type="submit"
                                className="modal-submit"
                                disabled={isSubmitting}
                            >
                                {isSubmitting ? 'Отправка...' : 'Записаться'}
                            </button>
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