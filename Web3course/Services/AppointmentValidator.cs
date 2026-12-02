using System.Text.RegularExpressions;
using Web3course.Models.Dtos;

namespace Web3course.Services
{
    /// <summary>
    /// Правила проверки заявки на приём — вынесены из контроллера,
    /// чтобы их можно было покрыть unit-тестами (работа № 11).
    /// </summary>
    public static class AppointmentValidator
    {
        private const int MinPhoneDigits = 10;
        private const int MaxPhoneDigits = 15;
        private const int MinNameLength = 2;
        private const int MaxNameLength = 120;
        private const int MaxMonthsAhead = 6;

        private static readonly Regex NameAllowedChars =
            new(@"^[А-Яа-яЁёA-Za-z\s\-]+$", RegexOptions.Compiled);

        /// <summary>
        /// Проверяет заявку и возвращает список ошибок.
        /// Пустой список означает, что данные корректны.
        /// </summary>
        /// <param name="dto">Данные заявки из тела запроса.</param>
        /// <param name="today">Текущая дата — передаётся параметром, чтобы тесты были детерминированными.</param>
        public static IReadOnlyList<string> Validate(AppointmentDto dto, DateTime today)
        {
            var errors = new List<string>();

            if (dto is null)
            {
                errors.Add("Тело запроса не может быть пустым.");
                return errors;
            }

            var name = (dto.Name ?? string.Empty).Trim();

            if (name.Length < MinNameLength)
            {
                errors.Add($"Имя должно содержать не меньше {MinNameLength} символов.");
            }
            else if (name.Length > MaxNameLength)
            {
                errors.Add($"Имя не должно быть длиннее {MaxNameLength} символов.");
            }
            else if (!NameAllowedChars.IsMatch(name))
            {
                errors.Add("Имя может содержать только буквы, пробел и дефис.");
            }

            var digitCount = (dto.Phone ?? string.Empty).Count(char.IsDigit);

            if (digitCount < MinPhoneDigits)
            {
                errors.Add($"В номере телефона должно быть не меньше {MinPhoneDigits} цифр.");
            }
            else if (digitCount > MaxPhoneDigits)
            {
                errors.Add($"В номере телефона должно быть не больше {MaxPhoneDigits} цифр.");
            }

            if (dto.Date == default)
            {
                errors.Add("Не указана дата приёма.");
            }
            else if (dto.Date.Date < today.Date)
            {
                errors.Add("Дата приёма не может быть в прошлом.");
            }
            else if (dto.Date.Date > today.Date.AddMonths(MaxMonthsAhead))
            {
                errors.Add($"Записаться можно не дальше чем на {MaxMonthsAhead} месяцев вперёд.");
            }

            if (dto.ServiceId <= 0)
            {
                errors.Add("Не выбрана услуга.");
            }

            return errors;
        }
    }
}
