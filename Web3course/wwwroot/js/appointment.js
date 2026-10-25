document.addEventListener('DOMContentLoaded', () => {
    const modal = document.getElementById('appointmentModal');
    if (!modal) return; // на страницах без модалки — выходим

    const closeBtn = document.getElementById('modalClose');
    const form = document.getElementById('appointmentForm');
    const success = document.getElementById('modalSuccess');
    const successText = document.getElementById('successText');
    const nameInput = document.getElementById('patientName');
    const phoneInput = document.getElementById('patientPhone');
    const serviceSel = document.getElementById('patientService');
    const errorName = document.getElementById('errorName');
    const errorPhone = document.getElementById('errorPhone');
    const dateInput = document.getElementById('patientDate');

    // Сегодняшняя дата
    if (dateInput) {
        const today = new Date().toISOString().split('T')[0];
        dateInput.min = today;
    }

    // Открытие модалки по кнопке
    document.querySelectorAll('.appointment-btn').forEach(btn => {
        btn.addEventListener('click', () => {
            const service = btn.dataset.service;
            if (service) serviceSel.value = service;

            // Сброс формы
            form.reset();
            form.style.display = 'block';
            success.classList.remove('active');
            clearErrors();
            if (dateInput) {
                const today = new Date().toISOString().split('T')[0];
                dateInput.min = today;
            }

            modal.classList.add('active');
            document.body.style.overflow = 'hidden';
        });
    });

    // Закрытие
    function closeModal() {
        modal.classList.remove('active');
        document.body.style.overflow = '';
    }

    closeBtn.addEventListener('click', closeModal);
    modal.addEventListener('click', (e) => {
        if (e.target === modal) closeModal();
    });
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && modal.classList.contains('active')) closeModal();
    });

    // Валидация
    function clearErrors() {
        nameInput.classList.remove('error');
        phoneInput.classList.remove('error');
        errorName.textContent = '';
        errorPhone.textContent = '';
    }

    nameInput.addEventListener('input', () => {
        nameInput.classList.remove('error');
        errorName.textContent = '';
    });

    phoneInput.addEventListener('input', () => {
        phoneInput.classList.remove('error');
        errorPhone.textContent = '';
    });

    // Отправка
    form.addEventListener('submit', (e) => {
        e.preventDefault();
        clearErrors();

        let isValid = true;

        // Имя: минимум 2 символа, только буквы/пробел/дефис
        const nameValue = nameInput.value.trim();
        const nameRegex = /^[А-Яа-яЁёA-Za-z\s\-]{2,}$/;
        if (!nameRegex.test(nameValue)) {
            nameInput.classList.add('error');
            errorName.textContent = 'Введите имя (только буквы, от 2 символов)';
            isValid = false;
        }

        // Телефон: цифры, +, (), -, пробелы; от 10 цифр
        const phoneValue = phoneInput.value.trim();
        const phoneRegex = /^[\d\s\+\-\(\)]{10,}$/;
        if (!phoneRegex.test(phoneValue)) {
            phoneInput.classList.add('error');
            errorPhone.textContent = 'Введите корректный номер телефона';
            isValid = false;
        }

        if (!isValid) return;

        // Успех
        const name = nameValue.split(' ')[0]; // первое слово
        successText.textContent = `Спасибо, ${name}! Мы перезвоним вам в течение 15 минут.`;
        form.style.display = 'none';
        success.classList.add('active');

        // Логирование для отладки (можно удалить)
        console.log('Заявка:', {
            name: nameValue,
            phone: phoneValue,
            service: serviceSel.value,
            date: dateInput ? dateInput.value : ''
        });

        // Авто-закрытие через 4 секунды
        setTimeout(() => {
            closeModal();
            form.style.display = 'block';
            success.classList.remove('active');
            form.reset();
        }, 4000);
    });
});