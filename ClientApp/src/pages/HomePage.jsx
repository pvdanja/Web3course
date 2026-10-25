export default function HomePage() {
    return (
        <div className="home-container">
            {/* Главный экран */}
            <section id="home" className="home-hero">
                <h1>Здоровье</h1>
            </section>

            {/* Информация */}
            <section className="home-info">
                <div className="home-info-window">
                    <div className="home-info-text">
                        <p className="home-info-title">
                            «Ваша семейная клиника «Здоровье»
                        </p>

                        <p>
                            Мы специализируемся на заботе о здоровье всей семьи:
                            от самых маленьких пациентов до людей серебряного возраста.
                            Наши врачи — это не просто высококлассные специалисты,
                            а внимательные собеседники, которые выслушают и найдут
                            решение любой проблемы.
                        </p>

                        <p>
                            Мы ценим доверие и строим долгосрочные отношения с каждым,
                            кто обращается к нам за помощью».
                        </p>
                    </div>
                </div>
            </section>
        </div>
    );
}