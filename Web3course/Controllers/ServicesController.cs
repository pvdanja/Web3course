using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using Web3course.Data;
using Web3course.Models;
using Web3course.Models.Dtos;

namespace Web3course.Controllers
{
    [ApiController]
    [Route("api/[controller]")]
    public class ServicesController : ControllerBase
    {
        private readonly ApplicationDbContext _context;

        public ServicesController(ApplicationDbContext context)
        {
            _context = context;
        }

        // GET: api/Services
        [HttpGet]
        public async Task<ActionResult<IEnumerable<ServiceDto>>> GetServices()
        {
            return await _context.Services
                .Select(s => new ServiceDto
                {
                    Id = s.Id,
                    Slug = s.Slug,
                    Title = s.Title,
                    Description = s.Description,
                    Image = s.ImageUrl,
                    Items = s.Items.Select(i => i.Text).ToList(),
                    Methods = s.Methods.Select(m => m.Text).ToList()
                })
                .ToListAsync();
        }

        // GET: api/Services/{slug}
        [HttpGet("{slug}")]
        public async Task<ActionResult<ServiceDto>> GetServiceBySlug(string slug)
        {
            var service = await _context.Services
                .Include(s => s.Items)
                .Include(s => s.Methods)
                .FirstOrDefaultAsync(s => s.Slug == slug);

            if (service == null)
            {
                return NotFound();
            }

            var dto = new ServiceDto
            {
                Id = service.Id,
                Slug = service.Slug,
                Title = service.Title,
                Description = service.Description,
                Image = service.ImageUrl,
                Items = service.Items.Select(i => i.Text).ToList(),
                Methods = service.Methods.Select(m => m.Text).ToList()
            };

            return Ok(dto);
        }
    }
}
