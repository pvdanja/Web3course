import { Link } from 'react-router-dom';

export default function ServiceCard({   }) {
    return (
        <Link to={`/services/${service.id}`} className="service-card">
            <div className="service-position">{service.title}</div>
            <div className="service-name">
                <ul>
                    {service.items.map((item, index) => (
                        <li key={index}>{item}</li>
                    ))}
                </ul>
            </div>
        </Link>
    );
}