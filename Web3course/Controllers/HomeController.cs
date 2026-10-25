using Microsoft.AspNetCore.Mvc;

namespace YourProject.Controllers
{
    public class HomeController : Controller
    {
        // Главная страница
        public IActionResult Index()
        {
            ViewData["Title"] = "Главная страница";
            return View();
        }

    }
}