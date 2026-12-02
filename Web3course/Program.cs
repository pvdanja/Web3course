using Microsoft.EntityFrameworkCore;
using Web3course.Data;

var builder = WebApplication.CreateBuilder(args);

// Add services to the container.
builder.Services.AddControllersWithViews();

// Add DbContext with PostgreSQL
builder.Services.AddDbContext<ApplicationDbContext>(options =>
    options.UseNpgsql(builder.Configuration.GetConnectionString("DefaultConnection")));

var app = builder.Build();

// Готовим базу при старте: применяем миграции и заполняем справочники.
// Нужно для запуска «с нуля» в Docker — схема создаётся без ручных команд.
using (var scope = app.Services.CreateScope())
{
    var services = scope.ServiceProvider.GetRequiredService<ApplicationDbContext>();

    // В тестах провайдер InMemory (не реляционный) — миграции там не нужны.
    if (services.Database.IsRelational())
    {
        services.Database.Migrate();
    }

    DbInitializer.Initialize(services);
}

if (!app.Environment.IsDevelopment())
{
    app.UseExceptionHandler("/Home/Error");
    app.UseHsts();
}

app.UseHttpsRedirection();

app.UseStaticFiles();

app.UseRouting();

app.UseAuthorization();

app.MapControllerRoute(
    name: "default",
    pattern: "{controller=Home}/{action=Index}/{id?}");

// The fallback MUST be the last route to avoid AmbiguousMatchException
app.MapFallbackToFile("index.html");

app.Run();

// Нужен для тестов: WebApplicationFactory<Program> обращается к классу точки входа.
public partial class Program { }
