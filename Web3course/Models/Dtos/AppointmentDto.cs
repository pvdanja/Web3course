using System;
using System.Text.Json.Serialization;

namespace Web3course.Models.Dtos
{
    public class AppointmentDto
    {
        [JsonPropertyName("id")]
        public int Id { get; set; }

        [JsonPropertyName("name")]
        public string Name { get; set; } = string.Empty;

        [JsonPropertyName("phone")]
        public string Phone { get; set; } = string.Empty;

        [JsonPropertyName("date")]
        public DateTime Date { get; set; }

        [JsonPropertyName("serviceId")]
        public int ServiceId { get; set; }
    }
}
