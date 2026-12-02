using Web3course.Models.Dtos;
using Web3course.Services;
using Xunit;

namespace Web3course.Tests
{
    public class AppointmentValidatorTests
    {
        private static readonly DateTime Today = new(2026, 11, 30);

        private static AppointmentDto Valid()
        {
            return new AppointmentDto
            {
                Name = "Иван Петров",
                Phone = "+7 (999) 123-45-67",
                Date = Today.AddDays(3),
                ServiceId = 1
            };
        }

        [Fact]
        public void ValidRequest_HasNoErrors()
        {
            var errors = AppointmentValidator.Validate(Valid(), Today);

            Assert.Empty(errors);
        }

        [Fact]
        public void EmptyName_ReturnsError()
        {
            var dto = Valid();
            dto.Name = "   ";

            var errors = AppointmentValidator.Validate(dto, Today);

            Assert.Contains(errors, e => e.Contains("2 символов"));
        }

        [Fact]
        public void NameWithDigits_ReturnsError()
        {
            var dto = Valid();
            dto.Name = "Иван 123";

            var errors = AppointmentValidator.Validate(dto, Today);

            Assert.Contains(errors, e => e.Contains("только буквы"));
        }

        [Fact]
        public void NameWithHyphen_IsAllowed()
        {
            var dto = Valid();
            dto.Name = "Анна-Мария Иванова";

            var errors = AppointmentValidator.Validate(dto, Today);

            Assert.DoesNotContain(errors, e => e.Contains("только буквы"));
        }

        [Fact]
        public void PhoneWithNineDigits_ReturnsError()
        {
            var dto = Valid();
            dto.Phone = "+7 999 123-45";

            var errors = AppointmentValidator.Validate(dto, Today);

            Assert.Contains(errors, e => e.Contains("10 цифр"));
        }

        [Fact]
        public void PhoneWithFormatting_IsAllowed()
        {
            var dto = Valid();
            dto.Phone = "8 (495) 123-45-67";

            var errors = AppointmentValidator.Validate(dto, Today);

            Assert.DoesNotContain(errors, e => e.Contains("цифр"));
        }

        [Fact]
        public void PhoneWithTooManyDigits_ReturnsError()
        {
            var dto = Valid();
            dto.Phone = "+7 999 123-45-67 890 123";

            var errors = AppointmentValidator.Validate(dto, Today);

            Assert.Contains(errors, e => e.Contains("не больше 15"));
        }

        [Fact]
        public void PastDate_ReturnsError()
        {
            var dto = Valid();
            dto.Date = Today.AddDays(-1);

            var errors = AppointmentValidator.Validate(dto, Today);

            Assert.Contains(errors, e => e.Contains("в прошлом"));
        }

        [Fact]
        public void TodayDate_IsAllowed()
        {
            var dto = Valid();
            dto.Date = Today;

            var errors = AppointmentValidator.Validate(dto, Today);

            Assert.DoesNotContain(errors, e => e.Contains("в прошлом"));
        }

        [Fact]
        public void DateTooFarInFuture_ReturnsError()
        {
            var dto = Valid();
            dto.Date = Today.AddMonths(7);

            var errors = AppointmentValidator.Validate(dto, Today);

            Assert.Contains(errors, e => e.Contains("6 месяцев"));
        }

        [Fact]
        public void EmptyService_ReturnsError()
        {
            var dto = Valid();
            dto.ServiceId = 0;

            var errors = AppointmentValidator.Validate(dto, Today);

            Assert.Contains(errors, e => e.Contains("услуга"));
        }

        [Fact]
        public void SeveralErrors_AreAllReported()
        {
            var dto = new AppointmentDto
            {
                Name = "1",
                Phone = "123",
                Date = Today.AddDays(-5),
                ServiceId = 0
            };

            var errors = AppointmentValidator.Validate(dto, Today);

            Assert.Equal(4, errors.Count);
        }
    }
}
