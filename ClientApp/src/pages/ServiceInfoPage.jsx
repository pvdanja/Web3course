import { useParams } from 'react-router-dom';
import { services } from '../data/mockData';

export default function ServiceInfoPage({ onBook }) { // <-- Добавили onBook сюда
    const { id } = useParams();
    const service = services.find(s => s.id === id);

    if (!service) return <h2 style={{ textAlign: 'center', marginTop: '50px', color: 'white' }}>Услуга не найдена</h2>;

    return (
        <div className="service-container">
            <div className="service-info-container">
                <div className="service-info-background">
                    <div className="main-info">{service.description}</div>
                    <div className="main-photo">
                        <img src={service.image} alt={service.title} />
                    </div>
                </div>
                <div className="head-other-info">
                    Методы диагностики:
                    <div className="service-info">
                        <ul>
                            {service.methods.map((method, index) => (
                                <li key={index}>{method}</li>
                            ))}
                        </ul>
                    </div>
                </div>
                <div className="appointment-block">
                    <button
                        type="button"
                        className="appointment-btn"
                        onClick={() => {
                            console.log('Кнопка нажата!');
                            onBook(service.title);
                        }}
                    >
                        Записаться на приём
                    </button>
                </div>
            </div>
        </div>
    );
}