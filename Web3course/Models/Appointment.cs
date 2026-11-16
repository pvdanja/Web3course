using System;

namespace Web3course.Models
{
    public class Appointment
    {
        public int Id { get; set; }
        public string PatientName { get; set; } = string.Empty;
        public string PatientPhone { get; set; } = string.Empty;
        public DateTime AppointmentDate { get; set; }
        
        // Foreign key to Service
        public int ServiceId { get; set; }
        public Service Service { get; set; } = null!;
    }
}
