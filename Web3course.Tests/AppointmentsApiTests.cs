using System.Net;
using System.Net.Http.Json;
using System.Text;
using System.Text.Json;
using Web3course.Models.Dtos;
using Xunit;

namespace Web3course.Tests
{
    public class AppointmentsApiTests : IClassFixture<ApiFactory>
    {
        private static readonly JsonSerializerOptions JsonOptions = new(JsonSerializerDefaults.Web);

        private readonly HttpClient _client;

        public AppointmentsApiTests(ApiFactory factory)
        {
            _client = factory.CreateClient();
        }

        private static object ValidRequest() => new
        {
            name = "Иван Петров",
            phone = "+7 (999) 123-45-67",
            date = DateTime.UtcNow.Date.AddDays(3),
            serviceId = 1
        };

        private Task<HttpResponseMessage> PostAsync(object payload)
        {
            var json = JsonSerializer.Serialize(payload, JsonOptions);
            return _client.PostAsync(
                "/api/appointments",
                new StringContent(json, Encoding.UTF8, "application/json"));
        }

        [Fact]
        public async Task PostValidRequest_Returns201AndLocation()
        {
            var response = await PostAsync(ValidRequest());

            Assert.Equal(HttpStatusCode.Created, response.StatusCode);
            Assert.NotNull(response.Headers.Location);
            Assert.Matches(@"/api/appointments/\d+$", response.Headers.Location!.ToString());
        }

        [Fact]
        public async Task PostEmptyName_Returns400()
        {
            var payload = new
            {
                name = "   ",
                phone = "+7 (999) 123-45-67",
                date = DateTime.UtcNow.Date.AddDays(3),
                serviceId = 1
            };

            var response = await PostAsync(payload);

            Assert.Equal(HttpStatusCode.BadRequest, response.StatusCode);
        }

        [Fact]
        public async Task PostShortPhone_Returns400()
        {
            var payload = new
            {
                name = "Иван Петров",
                phone = "+7 999 123-45",
                date = DateTime.UtcNow.Date.AddDays(3),
                serviceId = 1
            };

            var response = await PostAsync(payload);

            Assert.Equal(HttpStatusCode.BadRequest, response.StatusCode);
        }

        [Fact]
        public async Task PostDateInPast_Returns400()
        {
            var payload = new
            {
                name = "Иван Петров",
                phone = "+7 (999) 123-45-67",
                date = DateTime.UtcNow.Date.AddDays(-1),
                serviceId = 1
            };

            var response = await PostAsync(payload);

            Assert.Equal(HttpStatusCode.BadRequest, response.StatusCode);
        }

        [Fact]
        public async Task PostUnknownService_Returns404()
        {
            var payload = new
            {
                name = "Иван Петров",
                phone = "+7 (999) 123-45-67",
                date = DateTime.UtcNow.Date.AddDays(3),
                serviceId = 999
            };

            var response = await PostAsync(payload);

            Assert.Equal(HttpStatusCode.NotFound, response.StatusCode);
        }

        [Fact]
        public async Task PostInvalidJson_Returns400()
        {
            var response = await _client.PostAsync(
                "/api/appointments",
                new StringContent("{ \"name\": ", Encoding.UTF8, "application/json"));

            Assert.Equal(HttpStatusCode.BadRequest, response.StatusCode);
        }

        [Fact]
        public async Task CreatedAppointment_CanBeReadById()
        {
            var createResponse = await PostAsync(ValidRequest());
            var location = createResponse.Headers.Location!.ToString();

            var appointment = await _client.GetFromJsonAsync<AppointmentDto>($"{location}");

            Assert.NotNull(appointment);
            Assert.Equal("Иван Петров", appointment!.Name);
        }

        [Fact]
        public async Task GetAppointments_ReturnsList()
        {
            await PostAsync(ValidRequest());

            var response = await _client.GetAsync("/api/appointments");

            Assert.Equal(HttpStatusCode.OK, response.StatusCode);

            var appointments = await response.Content.ReadFromJsonAsync<List<AppointmentDto>>();
            Assert.NotNull(appointments);
            Assert.NotEmpty(appointments!);
        }
    }
}
