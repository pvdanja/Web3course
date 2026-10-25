using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;

namespace Web3course.Controllers
{
    public class ServicesController : Controller
    {
        public ActionResult Index()
        {
            ViewData["Title"] = "Услуги";
            return View();
        }

        public ActionResult NeurologyInfo()
        {
            ViewData["Title"] = "Неврология";
            return View();
        }

        public ActionResult GynecologyInfo()
        {
            ViewData["Title"] = "Гинекология";
            return View();
        }
        public ActionResult SurgeryInfo()
        {
            ViewData["Title"] = "Хирургия";
            return View();
        }
        public ActionResult PediatricSurgeryInfo()
        {
            ViewData["Title"] = "Детская хирургия";
            return View();
        }

    }
}
