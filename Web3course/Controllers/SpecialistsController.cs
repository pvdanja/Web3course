using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;

namespace Web3course.Controllers
{
    public class SpecialistsController : Controller
    {
        // GET: Specialists
        public ActionResult Index()
        {
            ViewData["Title"] = "Специалисты";
            return View();
        }
    }
}
