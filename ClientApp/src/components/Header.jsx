import { Link } from 'react-router-dom';

export default function Header() {
    return (
        <header className="home-header">
            <nav className="home-navigation">
                <Link to="/" className="nav-button">Главная</Link>
                <Link to="/services" className="nav-button">Услуги</Link>
                <Link to="/specialists" className="nav-button">Специалисты</Link>
                <a href="#info" className="nav-button nav-right">Информация</a>
            </nav>
        </header>
    );
}