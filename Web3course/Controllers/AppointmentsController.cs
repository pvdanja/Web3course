using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using Web3course.Data;
using Web3course.Models;
using Web3course.Models.Dtos;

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

        // POST: api/Appointments
        [HttpPost]
        public async Task<ActionResult<Appointment>> PostAppointment(AppointmentDto appointmentDto)
        {
            // Check if the service exists
            var serviceExists = await _context.Services.AnyAsync(s => s.Id == appointmentDto.ServiceId);
            if (!serviceExists)
            {
                return BadRequest("The specified service does not exist.");
            }

            var appointment = new Appointment
            {
                PatientName = appointmentDto.Name,
                PatientPhone = appointmentDto.Phone,
                AppointmentDate = appointmentDto.Date,
                ServiceId = appointmentDto.ServiceId
            };

            _context.Appointments.Add(appointment);
            await _context.SaveChangesAsync();

            return CreatedAtAction(nameof(PostAppointment), new { id = appointment.Id }, appointment);
        }
    }
}
