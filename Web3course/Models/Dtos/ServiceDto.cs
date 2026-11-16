using System.Collections.Generic;

namespace Web3course.Models.Dtos
{
    public class ServiceDto
    {
        public int Id { get; set; }
        public string Slug { get; set; } = string.Empty;
        public string Title { get; set; } = string.Empty;
        public string Description { get; set; } = string.Empty;
        public string Image { get; set; } = string.Empty;
        public List<string> Items { get; set; } = new List<string>();
        public List<string> Methods { get; set; } = new List<string>();
    }
}
