import { useParams } from 'react-router-dom';
import { useState, useEffect } from 'react';

export default function ServiceInfoPage({ onBook }) {
    const { id } = useParams();
    const [service, setService] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        fetch(`/api/services/${id}`)
            .then(response => {
                if (!response.ok) throw new Error('Service not found');
                return response.json();
            })
            .then(data => {
                setService(data);
                setLoading(false);
            })
            .catch(error => {
                console.error('Error fetching service:', error);
                setLoading(false);
            });
    }, [id]);

    if (loading) return <div style={{ textAlign: 'center', marginTop: '50px', color: 'white' }}>Загрузка...</div>;
    if (!service) return <h2 style={{ textAlign: 'center', marginTop: '50px', color: 'white' }}>Услуга не найдена</h2>;

    return (
        <div className="service-container">
            <div className="service-info-container">
                <div className="service-info-background">
                    <div className="main-info">{service.description}</div>
                    <div className="main-photo">
                        <img src={service.image} alt={service.title} decoding="async" />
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
                            onBook(service);
                        }}
                    >
                        Записаться на приём
                    </button>
                </div>
            </div>
        </div>
    );
}
