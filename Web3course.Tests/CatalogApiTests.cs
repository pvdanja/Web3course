using System.Net;
using System.Net.Http.Json;
using Web3course.Models.Dtos;
using Xunit;

namespace Web3course.Tests
{

    public class CatalogApiTests : IClassFixture<ApiFactory>
    {
        private readonly HttpClient _client;

        public CatalogApiTests(ApiFactory factory)
        {
            _client = factory.CreateClient();
        }

        [Fact]
        public async Task GetServices_ReturnsSeededCatalog()
        {
            var response = await _client.GetAsync("/api/services");

            Assert.Equal(HttpStatusCode.OK, response.StatusCode);

            var services = await response.Content.ReadFromJsonAsync<List<ServiceDto>>();

            Assert.NotNull(services);
            Assert.Equal(4, services!.Count);
            Assert.All(services, s => Assert.False(string.IsNullOrWhiteSpace(s.Slug)));
            Assert.All(services, s => Assert.NotEmpty(s.Items));
            Assert.All(services, s => Assert.NotEmpty(s.Methods));
        }

        [Fact]
        public async Task GetServiceBySlug_ReturnsFullCard()
        {
            var service = await _client.GetFromJsonAsync<ServiceDto>("/api/services/neurology");

            Assert.NotNull(service);
            Assert.Equal("Неврология", service!.Title);
            Assert.StartsWith("/img/", service.Image);
            Assert.Equal(6, service.Methods.Count);
            Assert.Equal(3, service.Items.Count);
        }

        [Fact]
        public async Task GetServiceByUnknownSlug_ReturnsNotFound()
        {
            var response = await _client.GetAsync("/api/services/no-such-service");

            Assert.Equal(HttpStatusCode.NotFound, response.StatusCode);
        }

        [Fact]
        public async Task GetDoctors_ReturnsSixDoctorsWithFields()
        {
            var doctors = await _client.GetFromJsonAsync<List<DoctorDto>>("/api/doctors");

            Assert.NotNull(doctors);
            Assert.Equal(6, doctors!.Count);
            Assert.All(doctors, d => Assert.False(string.IsNullOrWhiteSpace(d.Name)));
            Assert.All(doctors, d => Assert.False(string.IsNullOrWhiteSpace(d.Position)));
        }
    }
}
