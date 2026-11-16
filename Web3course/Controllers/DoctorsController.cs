using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using Web3course.Data;
using Web3course.Models.Dtos;

namespace Web3course.Controllers
{
    [ApiController]
    [Route("api/[controller]")]
    public class DoctorsController : ControllerBase
    {
        private readonly ApplicationDbContext _context;

        public DoctorsController(ApplicationDbContext context)
        {
            _context = context;
        }

        // GET: api/Doctors
        [HttpGet]
        public async Task<ActionResult<IEnumerable<DoctorDto>>> GetDoctors()
        {
            return await _context.Doctors
                .Select(d => new DoctorDto
                {
                    Id = d.Id,
                    Name = d.FullName,
                    Position = d.Specialization,
                    Photo = d.PhotoUrl
                })
                .ToListAsync();
        }
    }
}
