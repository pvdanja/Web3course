using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using Web3course.Data;
using Web3course.Models;
using Web3course.Models.Dtos;
using Web3course.Services;

namespace Web3course.Controllers
{
    [ApiController]
    [Route("api/[controller]")]
    public class AppointmentsController : ControllerBase
    {
        private readonly ApplicationDbContext _context;

        public AppointmentsController(ApplicationDbContext context)
        {
            _context = context;
        }

        // GET: api/Appointments
        // Список заявок — нужен администратору и используется в тестах.
        [HttpGet]
        public async Task<ActionResult<IEnumerable<AppointmentDto>>> GetAppointments()
        {
            var appointments = await _context.Appointments
                .AsNoTracking()
                .OrderByDescending(a => a.Id)
                .Select(a => new AppointmentDto
                {
                    Id = a.Id,
                    Name = a.PatientName,
                    Phone = a.PatientPhone,
                    Date = a.AppointmentDate,
                    ServiceId = a.ServiceId
                })
                .ToListAsync();

            return Ok(appointments);
        }

        // GET: api/Appointments/5
        [HttpGet("{id:int}")]
        public async Task<ActionResult<AppointmentDto>> GetAppointment(int id)
        {
            var appointment = await _context.Appointments
                .AsNoTracking()
                .FirstOrDefaultAsync(a => a.Id == id);

            if (appointment == null)
            {
                return NotFound();
            }

            return Ok(ToDto(appointment));
        }

        // POST: api/Appointments
        [HttpPost]
        public async Task<ActionResult<AppointmentDto>> PostAppointment(AppointmentDto appointmentDto)
        {
            // 1. Серверная валидация данных (правила вынесены в AppointmentValidator).
            var errors = AppointmentValidator.Validate(appointmentDto, DateTime.UtcNow.Date);
            if (errors.Count > 0)
            {
                return BadRequest(new { Errors = errors });
            }

            // 2. Ссылочная целостность: услуга должна существовать.
            var serviceExists = await _context.Services.AnyAsync(s => s.Id == appointmentDto.ServiceId);
            if (!serviceExists)
            {
                return NotFound(new { Message = $"Услуга с идентификатором {appointmentDto.ServiceId} не найдена." });
            }

            // 3. Сохранение.
            var appointment = new Appointment
            {
                PatientName = appointmentDto.Name.Trim(),
                PatientPhone = appointmentDto.Phone.Trim(),
                AppointmentDate = appointmentDto.Date,
                ServiceId = appointmentDto.ServiceId
            };

            _context.Appointments.Add(appointment);
            await _context.SaveChangesAsync();

            // 4. Ответ 201 с корректным Location на созданный ресурс.
            var result = ToDto(appointment);
            return Created($"/api/appointments/{appointment.Id}", result);
        }

        private static AppointmentDto ToDto(Appointment appointment) => new()
        {
            Id = appointment.Id,
            Name = appointment.PatientName,
            Phone = appointment.PatientPhone,
            Date = appointment.AppointmentDate,
            ServiceId = appointment.ServiceId
        };
    }
}
