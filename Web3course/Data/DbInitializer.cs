using System;
using System.Collections.Generic;
using System.Linq;
using Web3course.Models;

namespace Web3course.Data
{
    public static class DbInitializer
    {
        public static void Initialize(ApplicationDbContext context)
        {
            // Check if there are any services
            if (context.Services.Any())
            {
                return; // Database has already been seeded
            }

            var services = new List<Service>
            {
                new Service
                {
                    Slug = "neurology",
                    Title = "Неврология",
                    Description = "Неврология — это раздел медицины, который занимается диагностикой, лечением и профилактикой заболеваний центральной и периферической нервной системы. Наши неврологи помогают пациентам справиться с болями, нарушением движения, головокружениями, проблемами со сном и многими другими состояниями, влияющими на качество жизни.",
                    ImageUrl = "/img/nevrologia.webp",
                    Items = new List<ServiceItem>
                    {
                        new ServiceItem { Text = "Иглорефлексотерапия" },
                        new ServiceItem { Text = "Лечебные блокады" },
                        new ServiceItem { Text = "Плазмотерапия" }
                    },
                    Methods = new List<ServiceMethod>
                    {
                        new ServiceMethod { Text = "Осмотр невролога — проверка рефлексов, чувствительности, координации, силы мышц." },
                        new ServiceMethod { Text = "МРТ и КТ — исследование головного и спинного мозга, сосудов, позвоночника." },
                        new ServiceMethod { Text = "ЭЭГ (электроэнцефалография) — оценка работы головного мозга, выявление эпилептической активности." },
                        new ServiceMethod { Text = "ЭНМГ (электронейромиография) — проверка проводимости нервных волокон и мышц." },
                        new ServiceMethod { Text = "УЗИ сосудов шеи и головы — оценка кровотока, выявление атеросклероза и стенозов." },
                        new ServiceMethod { Text = "Лабораторные анализы — для исключения инфекций, аутоиммунных и обменных нарушений." }
                    }
                },
                new Service
                {
                    Slug = "gynecology",
                    Title = "Гинекология",
                    Description = "Гинекология — это раздел медицины, который занимается диагностикой, лечением и профилактикой заболеваний женской репродуктивной системы. Наши гинекологи помогают сохранить женское здоровье на всех этапах жизни: от подросткового возраста до менопаузы, а также сопровождают беременность и решают вопросы планирования семьи.",
                    ImageUrl = "/img/gynecology.webp",
                    Items = new List<ServiceItem>
                    {
                        new ServiceItem { Text = "Гинекологические манипуляции" },
                        new ServiceItem { Text = "Кольпоскопия" },
                        new ServiceItem { Text = "УЗИ в гинекологии" },
                        new ServiceItem { Text = "Маммография" }
                    },
                    Methods = new List<ServiceMethod>
                    {
                        new ServiceMethod { Text = "Гинекологический осмотр — на кресле с зеркалами, пальпация." },
                        new ServiceMethod { Text = "Кольпоскопия — осмотр шейки матки под увеличением." },
                        new ServiceMethod { Text = "УЗИ органов малого таза — трансвагинальное и трансабдоминальное." },
                        new ServiceMethod { Text = "Мазки на флору и цитологию — ПАП-тест, онкоцитология." },
                        new ServiceMethod { Text = "ПЦР-диагностика — выявление ИППП и вирусов." },
                        new ServiceMethod { Text = "Гормональные анализы — оценка работы яичников, щитовидной железы, гипофиза." },
                        new ServiceMethod { Text = "Биопсия эндометрия — при подозрении на гиперплазию или рак." },
                        new ServiceMethod { Text = "Гистероскопия — осмотр полости матки с помощью камеры." },
                        new ServiceMethod { Text = "Маммография и УЗИ молочных желёз — профилактика рака груди." }
                    }
                },
                new Service
                {
                    Slug = "surgery",
                    Title = "Хирургия",
                    Description = "Хирургия — это раздел медицины, который занимается диагностикой и оперативным лечением заболеваний, травм и деформаций различных органов и тканей. Наши хирурги выполняют как плановые, так и экстренные вмешательства, используя современное оборудование и малоинвазивные методики, которые сокращают сроки восстановления и минимизируют риск осложнений.",
                    ImageUrl = "/img/surgery.webp",
                    Items = new List<ServiceItem>
                    {
                        new ServiceItem { Text = "Лазерная хирургия" },
                        new ServiceItem { Text = "Лазерное удаление новообразований" }
                    },
                    Methods = new List<ServiceMethod>
                    {
                        new ServiceMethod { Text = "Осмотр хирурга — пальпация, оценка состояния тканей и органов." },
                        new ServiceMethod { Text = "УЗИ — органов брюшной полости, щитовидной железы, мягких тканей, вен." },
                        new ServiceMethod { Text = "МРТ и КТ — при сложных и глубоко расположенных патологиях." },
                        new ServiceMethod { Text = "Рентген — при травмах, переломах, заболеваниях лёгких." },
                        new ServiceMethod { Text = "Лабораторные анализы — общий, биохимия, коагулограмма, онкомаркеры." },
                        new ServiceMethod { Text = "Биопсия — взятие ткани на гистологическое исследование." },
                        new ServiceMethod { Text = "Эндоскопия — гастроскопия, колоноскопия, лапароскопия." }
                    }
                },
                new Service
                {
                    Slug = "pediatric-surgery",
                    Title = "Детская хирургия",
                    Description = "Детская хирургия — это раздел медицины, который занимается диагностикой и оперативным лечением заболеваний, травм и пороков развития у детей от рождения до 18 лет. Детский хирург учитывает анатомические и физиологические особенности растущего организма, поэтому лечение проходит в щадящем режиме с максимальным сохранением тканей и минимальным стрессом для ребёнка.",
                    ImageUrl = "/img/pediatricSurgery.webp",
                    Items = new List<ServiceItem>
                    {
                        new ServiceItem { Text = "Первичная консультация" },
                        new ServiceItem { Text = "Повторная консультация" }
                    },
                    Methods = new List<ServiceMethod>
                    {
                        new ServiceMethod { Text = "Осмотр детского хирурга — пальпация, оценка состояния тканей и органов." },
                        new ServiceMethod { Text = "УЗИ — органов брюшной полости, паховой области, мошонки, мягких тканей." },
                        new ServiceMethod { Text = "МРТ и КТ — при сложных патологиях и пороках развития." },
                        new ServiceMethod { Text = "Рентген — при травмах, переломах, аномалиях развития." },
                        new ServiceMethod { Text = "Лабораторные анализы — общий, биохимия, коагулограмма." },
                        new ServiceMethod { Text = "Эндоскопия — гастроскопия, колоноскопия (по показаниям)." },
                        new ServiceMethod { Text = "Консультации смежных специалистов — педиатр, уролог, невролог." }
                    }
                }
            };

            context.Services.AddRange(services);

            var doctors = new List<Doctor>
            {
                new Doctor { FullName = "Иванов Дмитрий Сергеевич", Specialization = "Врач-терапевт", PhotoUrl = "/img/doctor_1(F).webp" },
                new Doctor { FullName = "Федорова Анна Игоревна", Specialization = "Врач-кардиолог", PhotoUrl = "/img/doctor_2(F).webp" },
                new Doctor { FullName = "Петрова Елена Михайловна", Specialization = "Врач-невролог", PhotoUrl = "/img/doctor_3(F).webp" },
                new Doctor { FullName = "Смирнов Алексей Владимирович", Specialization = "Врач-педиатр", PhotoUrl = "/img/doctor_4(F).webp" },
                new Doctor { FullName = "Смирнов Олег Владимирович", Specialization = "Врач-хирург", PhotoUrl = "/img/spec5.webp" },
                new Doctor { FullName = "Фёдорова Ольга Николаевна", Specialization = "Врач-офтальмолог", PhotoUrl = "/img/spec6.webp" }
            };

            context.Doctors.AddRange(doctors);

            context.SaveChanges();
        }
    }
}
