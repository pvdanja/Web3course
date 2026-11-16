using System.Collections.Generic;

namespace Web3course.Models
{
    public class Service
    {
        public int Id { get; set; }
        public string Slug { get; set; } = string.Empty;
        public string Title { get; set; } = string.Empty;
        public string Description { get; set; } = string.Empty;
        public string ImageUrl { get; set; } = string.Empty;

        // Navigation properties
        public List<ServiceItem> Items { get; set; } = new List<ServiceItem>();
        public List<ServiceMethod> Methods { get; set; } = new List<ServiceMethod>();
    }

    public class ServiceItem
    {
        public int Id { get; set; }
        public string Text { get; set; } = string.Empty;
        public int ServiceId { get; set; }
        public Service Service { get; set; } = null!;
    }

    public class ServiceMethod
    {
        public int Id { get; set; }
        public string Text { get; set; } = string.Empty;
        public int ServiceId { get; set; }
        public Service Service { get; set; } = null!;
    }
}
