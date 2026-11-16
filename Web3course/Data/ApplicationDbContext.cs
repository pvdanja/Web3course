using Microsoft.EntityFrameworkCore;
using Web3course.Models;

namespace Web3course.Data
{
    public class ApplicationDbContext : DbContext
    {
        public ApplicationDbContext(DbContextOptions<ApplicationDbContext> options)
            : base(options)
        {
        }

        public DbSet<Service> Services { get; set; } = null!;
        public DbSet<ServiceItem> ServiceItems { get; set; } = null!;
        public DbSet<ServiceMethod> ServiceMethods { get; set; } = null!;
        public DbSet<Doctor> Doctors { get; set; } = null!;
        public DbSet<Appointment> Appointments { get; set; } = null!;

        protected override void OnModelCreating(ModelBuilder modelBuilder)
        {
            base.OnModelCreating(modelBuilder);

            // Configure Service-Item relationship
            modelBuilder.Entity<ServiceItem>()
                .HasOne(si => si.Service)
                .WithMany(s => s.Items)
                .HasForeignKey(si => si.ServiceId);

            // Configure Service-Method relationship
            modelBuilder.Entity<ServiceMethod>()
                .HasOne(sm => sm.Service)
                .WithMany(s => s.Methods)
                .HasForeignKey(sm => sm.ServiceId);
        }
    }
}
